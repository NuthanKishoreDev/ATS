from fastapi import APIRouter
from pydantic import BaseModel
from services.rag_engine import find_matching_candidates
from services.ranking_engine import rank_candidates

router = APIRouter()

class MatchRequest(BaseModel):
    jd_text: str
    top_k: int = 5

@router.post("/match")
async def match_candidates(request: MatchRequest):
    """
    Matches and ranks candidates against the provided JD.
    """
    # 1. Retrieve candidates
    # Using the JD text to search. Ideally, we might parse it first to query better, 
    # but using the full text for semantic search is a good starting point.
    retrieved_candidates = find_matching_candidates(request.jd_text, top_k=request.top_k)
    
    if not retrieved_candidates:
        return {"candidates": []}
    
    # 2. Rank candidates using LLM
    ranked_results = rank_candidates(request.jd_text, retrieved_candidates)
    
    return {"candidates": ranked_results}
