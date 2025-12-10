import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def parse_resume(resume_text: str):
    """
    Extracts structured data from a Resume using Gemini 1.5 Flash.
    """
    model = genai.GenerativeModel('models/gemini-2.5-flash')
    
    prompt = f"""
    You are an expert HR assistant. Extract the following from the Resume text below:
    - name (string)
    - email (string)
    - skills (list of strings)
    - experience_summary (list of strings, summarizing key roles)
    - education (list of strings)
    - years_of_experience (int, estimated total)
    
    Return ONLY valid JSON.
    
    Resume Text:
    {resume_text}
    """
    
    try:
        response = model.generate_content(prompt, generation_config={"response_mime_type": "application/json"})
        content = response.text
        return json.loads(content)
    except Exception as e:
        print(f"Error parsing resume: {e}")
        return {}
