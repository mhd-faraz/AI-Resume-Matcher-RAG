# resume_rag.py
import os
import re
import json
import pdfplumber
import chromadb
from chromadb.utils import embedding_functions
from tqdm import tqdm
from dotenv import load_dotenv

load_dotenv()

# ─── CONFIG ───────────────────────────────────────────
RESUME_DIR   = "./resumes"
CHROMA_PATH  = "./vector_store"
COLLECTION   = "resumes"
MODEL_NAME   = "all-MiniLM-L6-v2"

# ─── SECTION HEADERS ──────────────────────────────────
SECTION_HEADERS = [
    "education", "experience", "work experience",
    "skills", "technical skills", "projects",
    "certifications", "summary", "objective",
    "achievements", "languages", "publications"
]

# ══════════════════════════════════════════════════════
# STEP 1 — Extract text from PDF
# ══════════════════════════════════════════════════════
def extract_text_from_pdf(pdf_path: str) -> str:
    """Extracts clean text from a PDF file"""
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"  Warning: Could not read {pdf_path}: {e}")
    return text.strip()


# ══════════════════════════════════════════════════════
# STEP 2 — Split resume into smart chunks
# ══════════════════════════════════════════════════════
def chunk_resume(text: str, filename: str) -> list[dict]:
    """
    Splits resume text into section-based chunks.
    Example: Education chunk, Experience chunk, Skills chunk
    """
    chunks = []
    lines  = text.split("\n")

    current_section = "general"
    current_content = []

    for line in lines:
        line_clean = line.strip()
        if not line_clean:
            continue

        is_header = any(
            header in line_clean.lower()
            for header in SECTION_HEADERS
        )

        if is_header and len(line_clean) < 50:
            if current_content:
                chunk_text = "\n".join(current_content).strip()
                if len(chunk_text) > 30:
                    chunks.append({
                        "text":     chunk_text,
                        "section":  current_section,
                        "filename": filename
                    })
            current_section = line_clean.lower()
            current_content = [line_clean]
        else:
            current_content.append(line_clean)

    if current_content:
        chunk_text = "\n".join(current_content).strip()
        if len(chunk_text) > 30:
            chunks.append({
                "text":     chunk_text,
                "section":  current_section,
                "filename": filename
            })

    if not chunks:
        chunks.append({
            "text":     text[:3000],
            "section":  "full_resume",
            "filename": filename
        })

    return chunks


# ══════════════════════════════════════════════════════
# STEP 3 — Extract candidate name
# ══════════════════════════════════════════════════════
def extract_candidate_name(text: str, filename: str) -> str:
    """
    Searches first 5 lines for candidate name.
    Falls back to filename if not found.
    """
    lines = [l.strip() for l in text.split("\n") if l.strip()]

    for line in lines[:5]:
        if (re.match(r"^[A-Za-z\s\.\-]{3,40}$", line)
                and len(line.split()) <= 5
                and not any(kw in line.lower()
                            for kw in ["resume", "cv", "phone",
                                       "email", "address"])):
            return line.title()

    name = os.path.splitext(filename)[0]
    return name.replace("_", " ").replace("-", " ").title()


# ══════════════════════════════════════════════════════
# STEP 4 — Extract skills
# ══════════════════════════════════════════════════════
def extract_skills(text: str) -> list[str]:
    """Finds common technical skills mentioned in resume text"""
    common_skills = [
        "python", "java", "javascript", "typescript", "c++", "c#",
        "react", "angular", "vue", "node", "django", "flask", "fastapi",
        "sql", "mysql", "postgresql", "mongodb", "redis",
        "aws", "azure", "gcp", "docker", "kubernetes",
        "machine learning", "deep learning", "nlp", "data science",
        "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy",
        "git", "linux", "html", "css", "rest api", "graphql"
    ]
    text_lower = text.lower()
    found = [skill for skill in common_skills if skill in text_lower]
    return list(set(found))


# ══════════════════════════════════════════════════════
# STEP 5 — Setup ChromaDB
# ══════════════════════════════════════════════════════
def get_chroma_collection():
    """Creates or loads ChromaDB client and collection"""
    client = chromadb.PersistentClient(path=CHROMA_PATH)

    embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=MODEL_NAME
    )

    collection = client.get_or_create_collection(
        name=COLLECTION,
        embedding_function=embedding_fn,
        metadata={"hnsw:space": "cosine"}
    )
    return collection


# ══════════════════════════════════════════════════════
# STEP 6 — Process a single resume
# ══════════════════════════════════════════════════════
def process_single_resume(pdf_path: str, collection) -> dict:
    """
    Processes one PDF resume:
    1. Reads the file
    2. Chunks the content
    3. Stores in ChromaDB
    """
    filename = os.path.basename(pdf_path)

    text = extract_text_from_pdf(pdf_path)
    if not text:
        return {"status": "failed", "file": filename}

    name   = extract_candidate_name(text, filename)
    skills = extract_skills(text)
    chunks = chunk_resume(text, filename)

    for i, chunk in enumerate(chunks):
        doc_id = f"{filename}_chunk_{i}"

        collection.upsert(
            ids       = [doc_id],
            documents = [chunk["text"]],
            metadatas = [{
                "candidate_name": name,
                "resume_path":    pdf_path,
                "filename":       filename,
                "section":        chunk["section"],
                "skills":         json.dumps(skills),
                "chunk_index":    i,
                "total_chunks":   len(chunks)
            }]
        )

    return {
        "status":  "success",
        "file":    filename,
        "name":    name,
        "chunks":  len(chunks),
        "skills":  skills
    }


# ══════════════════════════════════════════════════════
# MAIN — Process all resumes
# ══════════════════════════════════════════════════════
def build_resume_database():
    """Processes all PDFs in the resumes/ folder and builds the vector DB"""

    print("\n" + "="*50)
    print("   RAG Resume Database Builder")
    print("="*50)

    pdf_files = [
        os.path.join(RESUME_DIR, f)
        for f in os.listdir(RESUME_DIR)
        if f.lower().endswith(".pdf")
    ]

    if not pdf_files:
        print(f"\n  No PDF files found in '{RESUME_DIR}/'")
        print("  Please add resume PDFs to the resumes/ folder.\n")
        return

    print(f"\n  Found {len(pdf_files)} resumes — starting processing...\n")

    collection = get_chroma_collection()
    results    = []

    for pdf_path in tqdm(pdf_files, desc="Processing resumes"):
        result = process_single_resume(pdf_path, collection)
        results.append(result)

        if result["status"] == "success":
            top_skills = ", ".join(result["skills"][:4])
            print(f"  [OK] {result['name']}"
                  f" — {result['chunks']} chunks"
                  f" — Skills: {top_skills}")
        else:
            print(f"  [FAILED] {result['file']}")

    success = sum(1 for r in results if r["status"] == "success")
    print(f"\n{'='*50}")
    print(f"  {success}/{len(pdf_files)} resumes stored successfully")
    print(f"  Total chunks in database: {collection.count()}")
    print(f"  Database saved at: {CHROMA_PATH}/")
    print(f"{'='*50}\n")


# ══════════════════════════════════════════════════════
if __name__ == "__main__":
    build_resume_database()