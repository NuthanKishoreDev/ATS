
import requests
import json

url = "http://localhost:8000/job/upload"
payload = {"jd_text": "We are looking for a Senior Python Developer with 5 years experience in FastAPI, Docker, and AWS."}
try:
    response = requests.post(url, json=payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
