import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_embedding(text: str, model="models/text-embedding-004"):
    """
    Generates embedding for the given text using Google Gemini API.
    """
    # Gemini embedding API expects a task_type or just returns 'embedding'
    # By default it works for retrieval if we don't specify task_type or specify correctly.
    # For simplicity, we just call embed_content.
    result = genai.embed_content(
        model=model,
        content=text,
        task_type="retrieval_document" # Suitable for storing in DB
    )
    return result['embedding']
