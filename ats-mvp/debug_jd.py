from services.jd_parser import parse_jd

test_jd = "Looking for a Python Engineer with FastAPI experience."
print("Testing JD Parser...")
try:
    result = parse_jd(test_jd)
    print("Result:", result)
except Exception as e:
    print(f"CRITICAL ERROR: {e}")
