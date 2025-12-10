# AI-Powered Applicant Tracking System (ATS) - Technical Documentation

## 1. Executive Summary
This project is a functional MVP of an AI-powered Applicant Tracking System. It leverages Google's Gemini 1.5 Flash LLM and text embeddings to automate the recruitment workflow. Key features include job description parsing, resume ingestion (local & external), semantic search (RAG), and intelligent candidate scoring/ranking.

## 2. System Architecture

### 2.1 High-Level Overview
The system follows a micro-service architecture style (monolithic code structure for MVP) with a clear separation of concerns:
- **Frontend**: Streamlit (Python) for a responsive, interactive UI.
- **Backend**: FastAPI (Python) serving REST endpoints.
- **AI/ML Layer**: 
    - **LLM**: Google Gemini 1.5 Flash (`models/gemini-flash-latest`).
    - **Embeddings**: Google Text Embeddings (`models/text-embedding-004`).
- **Storage**:
    - **Vector Store**: Custom JSON-based [LocalVectorStore](file:///d:/POC/ATS/ats-mvp/db/chroma_client.py#6-87) (mimicking ChromaDB) for embedding persistence.
    - **File System**: Local directory structure for raw resume files (`/data/resumes`, `/data/processed`, `/data/failed`).

### 2.2 Data Flow
1.  **JD Parsing**: valid Job Description text -> API -> LLM Extraction -> Structured JSON.
2.  **Ingestion**: 
    -   **Reading**: System reads PDFs/TXTs from `data/resumes`.
    -   **Parsing**: LLM extracts Skills, Experience, Education.
    -   **Embedding**: Summary text is vectorized.
    -   **Storage**: Vector + Metadata saved to `candidates_store.json`. Files moved to `data/processed`.
3.  **Screening (RAG + Ranking)**:
    -   **Retrieval**: JD is embedded -> Cosine Similarity Search against Candidate Vector Store -> Top K Candidates found.
    -   **Ranking**: Top K candidates + JD sent to LLM -> LLM evaluates Skill Match, Experience Fit, Pros/Cons -> Scored & Ranked List.

## 3. Technology Stack

| Component | Technology | Version / Model |
| :--- | :--- | :--- |
| **Language** | Python | 3.19 (Compatible) |
| **Backend Framework** | FastAPI | Latest |
| **Frontend Framework** | Streamlit | Latest |
| **LLM Provider** | Google Gemini API | `models/gemini-flash-latest` |
| **Embedding Model** | Google PaLM/Gemini | `models/text-embedding-004` |
| **Vector DB** | Local JSON Store | Custom Implementation |
| **PDF Processing** | `pypdf` | Latest |

## 4. API Reference

### 4.1 Job Routes
-   `POST /job/upload`: Parses a raw text Job Description.
    -   **Input**: `{"jd_text": "..."}`
    -   **Output**: JSON object with `skills`, `responsibilities`, `experience_level`, etc.

### 4.2 Candidate Routes
-   `POST /candidates/ingest`: Triggers background processing of local files in `data/resumes`.
-   `POST /candidates/ingest-external`: Triggers ingestion of mock data from external sources (LinkedIn, etc.).
-   `DELETE /candidates/reset`: Deletes the vector database file to clear all data.

### 4.3 Screening Routes
-   `POST /screen/match`: Semantic Search + AI Ranking.
    -   **Input**: `{"jd_text": "...", "top_k": 5}`
    -   **Output**: List of ranked candidates with `final_match_score`, `strengths`, `gaps`, etc.

## 5. Directory Structure
```
/ats-mvp
├── /api                 # FastAPI Route Handlers
│   ├── job_routes.py
│   ├── candidate_routes.py
│   └── screening_routes.py
├── /services            # Core Logic Layer
│   ├── jd_parser.py     # LLM Extraction
│   ├── resume_parser.py # LLM Extraction
│   ├── embedding_service.py # Vector Generation
│   ├── rag_engine.py    # Vector Search
│   ├── ranking_engine.py# LLM Scoring
│   ├── file_loader.py   # PDF/Text Reading
│   └── external_source_service.py # Mock Data
├── /db
│   └── chroma_client.py # Local Vector Store Implementation
├── /data                # Data Storage
│   ├── /resumes         # Inbox for new files
│   ├── /processed       # Successfully ingested files
│   ├── /failed          # Files that errored
│   └── candidates_store.json # The Vector DB
├── main.py              # Backend Entrypoint
├── app.py               # Frontend Entrypoint
├── requirements.txt     # Dependencies
└── .env                 # Configuration (API Keys)
```

## 6. Setup & Installation

1.  **Prerequisites**: Python 3.10+ installed.
2.  **Environment**:
    -   Create [.env](file:///d:/POC/ATS/ats-mvp/.env) file with `GOOGLE_API_KEY=your_key_here`.
3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Run Application**:
    -   **Backend**: `python -m uvicorn main:app --reload --port 8000`
    -   **Frontend**: `python -m streamlit run app.py --server.port 8501`

## 7. Future Improvements
-   **Authentication**: Add user login for HR recruiters.
-   **Real DB**: Migrate from JSON store to PostgreSQL/pgvector or a cloud Vector DB for scale.
-   **Cloud Storage**: Move file storage to AWS S3 / Google Cloud Storage.
-   **Detailed Analytics**: Dashboard for hiring funnel metrics.
