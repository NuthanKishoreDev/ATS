import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def parse_jd(jd_text: str):
    """
    Extracts structured data from a Job Description using Gemini 1.5 Flash.
    """
    model = genai.GenerativeModel('models/gemini-2.5-flash')
    
    prompt = f"""
    You are an expert HR assistant. Extract the following from the Job Description below:
    - skills (list of strings)
    - responsibilities (list of strings)
    - experience_level (string, e.g. "Senior", "Mid", "Junior")
    - years_of_experience (int, estimate if not explicit)
    - summary (short text summary of the role)

    Return ONLY valid JSON.
    
    Job Description:
    {jd_text}
    """
    
    try:
        response = model.generate_content(prompt, generation_config={"response_mime_type": "application/json"})
        content = response.text
        print(f"DEBUG: Gemini Raw Response: {content}")
        return json.loads(content)
    except Exception as e:
        print(f"Error parsing JD: {e}")
        # Return empty structure is bad if we want to debug. raising to let route handle it.
        raise e
