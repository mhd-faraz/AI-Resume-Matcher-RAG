# job_matcher.py
import os
import json
import chromadb
from chromadb.utils import embedding_functions

CHROMA_PATH = "./vector_store"
COLLECTION  = "resumes"
MODEL_NAME  = "all-MiniLM-L6-v2"
TOP_K       = 10


def get_collection():
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=MODEL_NAME
    )
    return client.get_collection(
        name=COLLECTION,
        embedding_function=embedding_fn
    )


def extract_keywords(text: str) -> list[str]:
    """Extracts important keywords from job description"""
    tech_keywords = [
        "python", "java", "javascript", "typescript", "c++",
        "react", "node", "django", "flask", "fastapi",
        "sql", "postgresql", "mysql", "mongodb", "redis",
        "aws", "azure", "gcp", "docker", "kubernetes",
        "machine learning", "deep learning", "nlp", "tensorflow",
        "pytorch", "scikit-learn", "pandas", "spark", "kafka",
        "airflow", "terraform", "linux", "git", "rest api",
        "microservices", "bert", "transformers", "huggingface",
        "mlflow", "kubeflow", "grafana", "prometheus"
    ]
    text_lower = text.lower()
    return [kw for kw in tech_keywords if kw in text_lower]


def calculate_match_score(
    jd_keywords: list[str],
    candidate_skills_json: str,
    semantic_distance: float
) -> float:
    """
    Calculates final match score (0-100):
    - 60% semantic similarity
    - 40% keyword overlap
    """
    # Semantic score (chromadb returns distance, lower = better)
    semantic_score = max(0, (1 - semantic_distance) * 100)

    # Keyword overlap score
    try:
        candidate_skills = json.loads(candidate_skills_json)
    except Exception:
        candidate_skills = []

    if jd_keywords:
        overlap = len(set(jd_keywords) & set(candidate_skills))
        keyword_score = (overlap / len(jd_keywords)) * 100
    else:
        keyword_score = 0

    final_score = (0.6 * semantic_score) + (0.4 * keyword_score)
    return round(min(final_score, 100), 1)


def generate_reasoning(
    name: str,
    matched_skills: list[str],
    score: float,
    section: str
) -> str:
    """Generates human-readable match reasoning"""
    if score >= 80:
        strength = "Strong"
    elif score >= 60:
        strength = "Good"
    else:
        strength = "Partial"

    skills_str = ", ".join(matched_skills[:5]) if matched_skills else "general skills"
    return (
        f"{strength} match for {name}. "
        f"Relevant skills found: {skills_str}. "
        f"Best matching section: {section}."
    )


def match_jobs(job_description: str) -> dict:
    """
    Core matching function:
    1. Takes job description as input
    2. Searches ChromaDB for similar resume chunks
    3. Scores and ranks candidates
    4. Returns structured JSON output
    """
    collection  = get_collection()
    jd_keywords = extract_keywords(job_description)

    # Semantic search — get top K*2 chunks then deduplicate by candidate
    results = collection.query(
        query_texts=[job_description],
        n_results=min(TOP_K * 2, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    # Deduplicate — keep best chunk per candidate
    seen_candidates = {}
    for doc, meta, dist in zip(documents, metadatas, distances):
        name = meta.get("candidate_name", "Unknown")
        if name not in seen_candidates or dist < seen_candidates[name]["distance"]:
            seen_candidates[name] = {
                "metadata": meta,
                "document": doc,
                "distance": dist
            }

    # Score each unique candidate
    scored = []
    for name, data in seen_candidates.items():
        meta     = data["metadata"]
        score    = calculate_match_score(
            jd_keywords,
            meta.get("skills", "[]"),
            data["distance"]
        )
        try:
            skills = json.loads(meta.get("skills", "[]"))
        except Exception:
            skills = []

        matched_skills = list(set(jd_keywords) & set(skills))

        scored.append({
            "candidate_name":    name,
            "resume_path":       meta.get("resume_path", ""),
            "match_score":       score,
            "matched_skills":    matched_skills,
            "relevant_excerpts": [data["document"][:200]],
            "reasoning":         generate_reasoning(
                                     name, matched_skills,
                                     score, meta.get("section", "general")
                                 )
        })

    # Sort by score descending
    scored.sort(key=lambda x: x["match_score"], reverse=True)
    top_matches = scored[:TOP_K]

    return {
        "job_description": job_description[:300] + "...",
        "total_candidates_searched": len(seen_candidates),
        "top_matches": top_matches
    }


def match_from_file(jd_path: str) -> dict:
    """Loads a job description from file and runs matching"""
    with open(jd_path, "r") as f:
        jd_text = f.read()
    return match_jobs(jd_text)


def display_results(result: dict):
    """Prints results in clean readable format"""
    print("\n" + "="*60)
    print("  JOB MATCHING RESULTS")
    print("="*60)
    print(f"  Candidates searched: {result['total_candidates_searched']}")
    print(f"  Top {len(result['top_matches'])} matches:\n")

    for i, match in enumerate(result["top_matches"], 1):
        print(f"  #{i}  {match['candidate_name']}")
        print(f"       Score       : {match['match_score']}/100")
        print(f"       Skills Match: {', '.join(match['matched_skills'][:5]) or 'None'}")
        print(f"       Reasoning   : {match['reasoning']}")
        print()

    print("="*60 + "\n")


if __name__ == "__main__":
    import sys

    jd_files = [
        "job_descriptions/ml_engineer.txt",
        "job_descriptions/nlp_engineer.txt",
        "job_descriptions/data_engineer.txt",
        "job_descriptions/backend_developer.txt",
        "job_descriptions/devops_engineer.txt"
    ]

    # Run against all 5 job descriptions
    for jd_file in jd_files:
        if os.path.exists(jd_file):
            print(f"\n  Matching: {jd_file}")
            result = match_from_file(jd_file)
            display_results(result)

            # Save output to JSON
            out_file = jd_file.replace(
                "job_descriptions/", "outputs/"
            ).replace(".txt", "_results.json")
            os.makedirs("outputs", exist_ok=True)
            with open(out_file, "w") as f:
                json.dump(result, f, indent=2)
            print(f"  Results saved: {out_file}")