# AI-Powered ATS MVP

An AI-driven Applicant Tracking System that parses Job Descriptions and Resumes, generates embeddings, and performs RAG-based matching to find the best candidates.

## Features
- **Job Description Parsing**: Extracts skills, responsibilities, and requirements using LLMs.
- **Resume Parsing**: Structured extraction of candidate data.
- **Semantic Search**: Uses ChromaDB for vector similarity search.
- **AI Scoring**: Ranks candidates based on weighted criteria (skills, experience, fit).
- **Explanation**: Provides reasoning for the match score.

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set up environment:
   - Copy `.env.example` to `.env`
   - Add your OpenAI API Key.
3. Run Backend:
   ```bash
   uvicorn main:app --reload
   ```
4. Run Frontend:
   ```bash
   streamlit run app.py
   ```
