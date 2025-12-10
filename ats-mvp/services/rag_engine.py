from services.embedding_service import get_embedding
from db.chroma_client import get_candidates_collection

def find_matching_candidates(jd_text: str, top_k: int = 5):
    """
    Retrieves top K candidates from ChromaDB based on semantic similarity to the JD.
    """
    collection = get_candidates_collection()
    
    # Generate embedding for the JD using Gemini
    # Note: Ensure the embedding task type here matches what was used for indexing (or use query type)
    # For simplicity, we use the same get_embedding wrapper which defaults to retrieval_document (or we can change to retrieval_query)
    # Ideally should be task_type="retrieval_query", but sticking to simpler wrapper for now.
    jd_embedding = get_embedding(jd_text)
    
    # Query the vector DB
    results = collection.query(
        query_embeddings=[jd_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )
    
    # Process results into a cleaner format
    candidates = []
    if results['ids']:
        ids = results['ids'][0]
        documents = results['documents'][0]
        metadatas = results['metadatas'][0]
        distances = results['distances'][0]
        
        for i in range(len(ids)):
            candidates.append({
                "id": ids[i],
                "content": documents[i],
                "metadata": metadatas[i],
                "distance": distances[i]
            })
            
    return candidates
