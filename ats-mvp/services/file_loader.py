import os
import pypdf
from typing import List, Dict

def load_resumes(directory: str) -> List[Dict[str, str]]:
    """
    Loads text from PDF/TXT files in the specified directory.
    Returns a list of dicts: [{'filename': ..., 'content': ...}]
    """
    resumes = []
    if not os.path.exists(directory):
        os.makedirs(directory)
        return resumes

    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)
        content = ""
        
        try:
            if filename.endswith(".pdf"):
                with open(file_path, "rb") as f:
                    pdf = pypdf.PdfReader(f)
                    for page in pdf.pages:
                        content += page.extract_text() + "\n"
            elif filename.endswith(".txt"):
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
            else:
                continue # Skip unsupported
            
            if content.strip():
                resumes.append({"filename": filename, "content": content})
                
        except Exception as e:
            print(f"Error loading {filename}: {e}")

    return resumes
