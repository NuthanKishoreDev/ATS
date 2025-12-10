import os
import json
import numpy as np

# Mocking ChromaDB client structure for minimal code change
class LocalVectorStore:
    def __init__(self, name):
        self.name = name
        self.file_path = f"./data/{name}_store.json"
        self.data = self._load()

    def _load(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, "r") as f:
                return json.load(f)
        return {"ids": [], "embeddings": [], "documents": [], "metadatas": []}

    def _save(self):
        # Convert numpy arrays to lists for JSON serialization
        data_to_save = self.data.copy()
        # Ensure embeddings are lists
        if isinstance(data_to_save["embeddings"], list) and len(data_to_save["embeddings"]) > 0 and isinstance(data_to_save["embeddings"][0], np.ndarray):
             data_to_save["embeddings"] = [e.tolist() for e in data_to_save["embeddings"]]
        
        with open(self.file_path, "w") as f:
            json.dump(data_to_save, f)

    def upsert(self, ids, embeddings, documents, metadatas):
        # Simple implementation: Overwrite if ID exists, else append
        # For MVP, we can just append or replace.
        
        current_ids = self.data["ids"]
        
        for i, doc_id in enumerate(ids):
            if doc_id in current_ids:
                idx = current_ids.index(doc_id)
                self.data["embeddings"][idx] = embeddings[i]
                self.data["documents"][idx] = documents[i]
                self.data["metadatas"][idx] = metadatas[i]
            else:
                self.data["ids"].append(doc_id)
                self.data["embeddings"].append(embeddings[i])
                self.data["documents"].append(documents[i])
                self.data["metadatas"].append(metadatas[i])
        
        self._save()

    def query(self, query_embeddings, n_results=5, include=None):
        # Perform cosine similarity
        if not self.data["embeddings"]:
            return {"ids": [[]], "documents": [[]], "metadatas": [[]], "distances": [[]]}

        # Convert to numpy
        db_embeddings = np.array(self.data["embeddings"]) # Shape: (N, D)
        query_embedding = np.array(query_embeddings[0]) # Shape: (D,) assuming single query
        
        # Normalize
        norm_db = np.linalg.norm(db_embeddings, axis=1, keepdims=True)
        norm_query = np.linalg.norm(query_embedding)
        
        # Avoid division by zero
        norm_db[norm_db == 0] = 1
        if norm_query == 0:
            norm_query = 1

        # Cosine Similarity: (A . B) / (|A| * |B|)
        # We want Cosine Distance = 1 - Cosine Similarity usually, but Chroma returns Distance (L2 usually) or Cosine Distance.
        # Let's return 1 - CosSim as distance.
        
        sims = np.dot(db_embeddings, query_embedding) / (norm_db.flatten() * norm_query)
        distances = 1 - sims
        
        # Get top K
        sorted_indices = np.argsort(distances)[:n_results]
        
        res_ids = [self.data["ids"][i] for i in sorted_indices]
        res_docs = [self.data["documents"][i] for i in sorted_indices]
        res_meta = [self.data["metadatas"][i] for i in sorted_indices]
        res_dist = [float(distances[i]) for i in sorted_indices]
        
        return {
            "ids": [res_ids],
            "documents": [res_docs],
            "metadatas": [res_meta],
            "distances": [res_dist]
        }


class ChromaClient:
    _instance = None

    @classmethod
    def get_collection(cls, name: str):
        # Return a lightweight store instead of real Chroma collection
        # Ensure data dir exists
        if not os.path.exists("./data"):
            os.makedirs("./data")
            
        return LocalVectorStore(name)

# Helper to easily get collections
def get_candidates_collection():
    return ChromaClient.get_collection("candidates")

def get_jobs_collection():
    return ChromaClient.get_collection("jobs")
