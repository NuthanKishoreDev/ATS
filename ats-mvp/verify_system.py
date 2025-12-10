import requests
import time
import sys

BASE_URL = "http://localhost:8000"
UI_URL = "http://localhost:8501"

def wait_for_service(url, name, retries=10):
    print(f"Waiting for {name} at {url}...")
    for i in range(retries):
        try:
            requests.get(url)
            print(f"{name} is up!")
            return True
        except requests.exceptions.ConnectionError:
            time.sleep(2)
            print(f"Retrying {name} ({i+1}/{retries})...")
    print(f"{name} failed to start.")
    return False

def test_flow():
    # 1. Check UI Accessibility
    if not wait_for_service(UI_URL, "Streamlit UI"):
        return

    # 2. Check Backend Health
    if not wait_for_service(BASE_URL, "FastAPI Backend"):
        return

    # 3. Upload JD (Simulating UI "Parse JD")
    print("\n--- Testing JD Upload ---")
    jd_text = """
    We are looking for a Senior Python Developer with experience in FastAPI, Docker, and AWS.
    Must have 5+ years of experience.
    """
    try:
        response = requests.post(f"{BASE_URL}/job/upload", json={"jd_text": jd_text})
        if response.status_code == 200:
            print("✅ JD Upload Successful")
            print("Extracted Skills:", response.json().get("skills"))
        else:
            print(f"❌ JD Upload Failed: {response.text}")
            return
    except Exception as e:
        print(f"❌ Error uploading JD: {e}")
        return

    # 4. Ingest Candidates (Simulating UI "Ingest Resumes")
    print("\n--- Testing Candidate Ingestion ---")
    try:
        # Note: This runs in background, so we might not see immediate effect if we query instantly
        # But we can trigger it.
        response = requests.post(f"{BASE_URL}/candidates/ingest")
        if response.status_code == 200:
            print("✅ Ingestion Triggered")
            time.sleep(5) # Wait for background task
        else:
            print(f"❌ Ingestion Failed: {response.text}")
            return
    except Exception as e:
        print(f"❌ Error triggering ingestion: {e}")
        return

    # 5. Match Candidates (Simulating UI "Find Best Matches")
    print("\n--- Testing Matching ---")
    try:
        response = requests.post(f"{BASE_URL}/screen/match", json={"jd_text": jd_text, "top_k": 3})
        if response.status_code == 200:
            data = response.json()
            candidates = data.get("candidates", [])
            print(f"✅ Matching Successful. Found {len(candidates)} candidates.")
            for c in candidates:
                meta = c.get('metadata', {})
                score = c.get('score', {})
                print(f" - Candidate: {meta.get('name')} | Score: {score.get('final_match_score')}")
        else:
            print(f"❌ Matching Failed: {response.text}")
    except Exception as e:
        print(f"❌ Error matching: {e}")

if __name__ == "__main__":
    test_flow()
