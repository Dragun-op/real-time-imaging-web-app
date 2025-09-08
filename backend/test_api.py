import requests
import os

BASE = "http://127.0.0.1:5000"

# Always resolve absolute path
TEST_FILE = os.path.join(os.path.dirname(__file__), "uploads", "test_dicom.dcm")

print("\n--- / (index) ---")
print(requests.get(BASE).text)

print("\n--- /predict ---")
with open(TEST_FILE, "rb") as f:
    resp = requests.post(f"{BASE}/predict", files={"file": f})
    print("Status:", resp.status_code)
    try:
        print("JSON:", resp.json())
    except Exception:
        print("Raw:", resp.text)

print("\n--- /upload ---")
with open(TEST_FILE, "rb") as f:
    resp = requests.post(
        f"{BASE}/upload",
        files={"file": f},
        data={"name": "John Doe", "age": "45", "sex": "M"}
    )
    print("Status:", resp.status_code)
    try:
        print("JSON:", resp.json())
    except Exception:
        print("Raw:", resp.text)

print("\n--- /cases ---")
resp = requests.get(f"{BASE}/cases")
print("Status:", resp.status_code)
try:
    print("JSON:", resp.json())
except Exception:
    print("Raw:", resp.text)
