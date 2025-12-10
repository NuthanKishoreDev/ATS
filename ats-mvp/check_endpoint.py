import requests
import time

URL = "http://localhost:8000/candidates/ingest-external"

print(f"Checking {URL}...")
try:
    response = requests.post(URL)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
