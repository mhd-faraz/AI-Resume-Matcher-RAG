# 🤖 AI Resume Matcher using RAG (Retrieval-Augmented Generation)

An end-to-end AI system that matches candidate resumes with job descriptions using **vector search, embeddings, and skill extraction**.  
This project simulates how modern ATS (Applicant Tracking Systems) and AI hiring tools work.

---

## 🚀 Features

- 📄 Resume Parsing & Skill Extraction  
- 📊 Job Description Matching  
- 🤖 RAG-based Candidate Retrieval (Vector DB)  
- 🏆 Candidate Ranking (Match Score 0–100)  
- 📈 Data Visualization (Top Candidates)  
- 📂 Multi-Job Comparison  

---

## 🧠 How It Works (Architecture)

1. **Resume Ingestion**
   - Resumes are processed and converted into chunks

2. **Embedding Generation**
   - Text is converted into numerical vectors using transformer models

3. **Vector Storage**
   - Stored in ChromaDB (Vector Database)

4. **Query (Job Description)**
   - Job description is embedded and searched against stored resumes

5. **Matching Logic**
   - Top candidates are retrieved based on similarity score

6. **Scoring & Ranking**
   - Candidates ranked with match score (0–100)

---

## 🛠 Tech Stack & Libraries

### 🔹 Core Language
- **Python 3.10+**

---

### 🔹 Libraries Used

#### 1. Data Processing
- **pandas**
  - Used for handling structured data (tables, results)
  - Helps in creating DataFrames for candidate ranking

- **json**
  - Used for reading and writing structured data

---

#### 2. Visualization
- **matplotlib**
  - Used to create bar charts for candidate comparison
  - Example: Top 10 candidates vs match score

---

#### 3. AI / NLP / Embeddings
- **transformers (HuggingFace)**
  - Used for tokenization and embedding generation
  - Converts text → numerical vectors

---

#### 4. Vector Database
- **chromadb**
  - Stores embeddings of resumes
  - Enables fast similarity search (RAG system)

---

#### 5. Custom Modules

- `resume_rag.py`
  - Handles:
    - Embedding generation
    - Skill extraction
    - ChromaDB collection creation

- `job_matcher.py`
  - Handles:
    - Matching resumes with job descriptions
    - Ranking candidates
    - Returning top matches

---

## 📂 Project Structure
