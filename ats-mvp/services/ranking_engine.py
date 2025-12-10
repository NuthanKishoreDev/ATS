import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def rank_candidates(jd_text: str, candidates: list):
    """
    Takes a list of retrieved candidates and uses Gemini 1.5 Flash to score and rank them against the JD.
    """
    model = genai.GenerativeModel('models/gemini-2.5-flash')
    
    scored_candidates = []
    
    for candidate in candidates:
        candidate_summary = candidate['content']
        candidate_metadata = candidate['metadata']
        
        prompt = f"""
        You are an expert technical recruiter. Evaluate the candidate below against the Job Description.

        Job Description:
        {jd_text}

        Candidate Profile:
        {candidate_summary}
        
        Candidate Metadata:
        {json.dumps(candidate_metadata)}

        Provide a structured evaluation in JSON format with the following keys:
        - skill_match_score (0-100)
        - experience_match_score (0-100)
        - fit_score (0-100)
        - matched_skills (list)
        - missing_skills (list)
        - strengths (list)
        - gaps (list)
        - final_match_score (0-100, weighted average)
        - summary (1-2 sentences reasoning)

        Return ONLY valid JSON.
        """
        
        try:
            response = model.generate_content(prompt, generation_config={"response_mime_type": "application/json"})
            content = response.text
            score_data = json.loads(content)
            
            # Merge score data with candidate info
            scored_candidates.append({
                **candidate,
                "score": score_data
            })
            
        except Exception as e:
            print(f"Error scoring candidate {candidate['id']}: {e}")
            scored_candidates.append({
                **candidate,
                "score": {"final_match_score": 0, "summary": f"Error in scoring: {str(e)}"}
            })

    # Sort by final match score descending
    scored_candidates.sort(key=lambda x: x["score"].get("final_match_score", 0), reverse=True)
    
    return scored_candidates
