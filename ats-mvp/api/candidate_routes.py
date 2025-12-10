from fastapi import APIRouter, BackgroundTasks
from services.file_loader import load_resumes
from services.resume_parser import parse_resume
from services.embedding_service import get_embedding
from db.chroma_client import get_candidates_collection
import uuid
import shutil
import os

router = APIRouter()

DATA_DIR = "./data/resumes"
PROCESSED_DIR = "./data/processed"
FAILED_DIR = "./data/failed"

# Ensure directories exist
for d in [PROCESSED_DIR, FAILED_DIR]:
    os.makedirs(d, exist_ok=True)

def process_resumes_task():
    """
    Background task to load, parse, embed, and store resumes.
    Moves processed files to /processed and failed ones to /failed.
    """
    # 1. Load Resumes
    resumes = load_resumes(DATA_DIR)
    if not resumes:
        print("No resumes found in data/resumes")
        return

    collection = get_candidates_collection()
    
    # 2. Process each resume
    ids = []
    documents = []
    metadatas = []
    embeddings = []
    
    successful_files = [] # Track files to move on success

    for resume in resumes:
        filename = resume["filename"]
        source_path = os.path.join(DATA_DIR, filename)
        
        try:
            # Parse Resume
            parsed_data = parse_resume(resume["content"])
            
            # Create a summary text for embedding
            summary_text = f"Skills: {', '.join(parsed_data.get('skills', []))}. " \
                           f"Experience: {'; '.join(parsed_data.get('experience_summary', []))}. " \
                           f"Education: {'; '.join(parsed_data.get('education', []))}."
            
            embedding = get_embedding(summary_text)
            
            # Prepare for Chroma
            candidate_id = str(uuid.uuid4())
            ids.append(candidate_id)
            documents.append(resume["content"]) 
            metadatas.append({
                "filename": filename,
                "name": parsed_data.get("name", "Unknown"),
                "email": parsed_data.get("email", "Unknown"),
                "parsed_json": str(parsed_data)
            })
            embeddings.append(embedding)
            
            successful_files.append(filename)
            print(f"Processed {filename}")
            
        except Exception as e:
            print(f"Failed to process {filename}: {e}")
            # Move to failed immediately
            if os.path.exists(source_path):
                shutil.move(source_path, os.path.join(FAILED_DIR, filename))

    # 3. Upsert to Chroma
    if ids:
        try:
            collection.upsert(
                ids=ids,
                embeddings=embeddings,
                documents=documents,
                metadatas=metadatas
            )
            print(f"Successfully ingested {len(ids)} candidates.")
            
            # Move successful files
            for filename in successful_files:
                src = os.path.join(DATA_DIR, filename)
                dst = os.path.join(PROCESSED_DIR, filename)
                if os.path.exists(src):
                    shutil.move(src, dst)
        except Exception as e:
            print(f"Error during upsert, not moving successful files: {e}")

@router.post("/ingest")
async def ingest_candidates(background_tasks: BackgroundTasks):
    """
    Triggers the resume ingestion process in the background.
    """
    background_tasks.add_task(process_resumes_task)
    return {"message": "Candidate ingestion started in background."}

@router.delete("/reset")
async def reset_database():
    """
    Clears the candidate database.
    """
    try:
        # Assuming LocalVectorStore saves to ./data/candidates_store.json based on previous context
        db_path = "./data/candidates_store.json" 
        if os.path.exists(db_path):
            os.remove(db_path)
            return {"message": "Database reset successfully."}
        else:
             return {"message": "Database was already empty."}
    except Exception as e:
        return {"error": f"Failed to reset database: {e}"}

from services.external_source_service import fetch_mock_external_candidates

def process_external_candidates_task():
    """
    Background task to fetch and ingest mock external candidates.
    """
    candidates = fetch_mock_external_candidates()
    collection = get_candidates_collection()
    
    ids = []
    documents = []
    metadatas = []
    embeddings = []

    print(f"Fetching {len(candidates)} external candidates...")

    for cand in candidates:
        try:
            # Create a summary text for embedding
            summary_text = f"Skills: {', '.join(cand['skills'])}. " \
                           f"Experience: {cand['experience']}. " \
                           f"Summary: {cand['summary']}."
            
            embedding = get_embedding(summary_text)
            
            candidate_id = str(uuid.uuid4())
            ids.append(candidate_id)
            documents.append(cand['summary']) 
            metadatas.append({
                "filename": f"external_{cand['source']}",
                "name": cand['name'],
                "email": cand['email'],
                "parsed_json": str(cand), # Storing the whole dict as string
                "source": cand['source'] # Add source to metadata
            })
            embeddings.append(embedding)
            
        except Exception as e:
            print(f"Failed to process external candidate {cand['name']}: {e}")

    if ids:
        collection.upsert(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )
        print(f"Successfully ingested {len(ids)} external candidates.")

@router.post("/ingest-external")
async def ingest_external_candidates(background_tasks: BackgroundTasks):
    """
    Triggers ingestion from mock external sources.
    """
    background_tasks.add_task(process_external_candidates_task)
    return {"message": "External candidate ingestion started."}
