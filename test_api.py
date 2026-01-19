import requests
import json
import time

API_URL = "http://localhost:8000/api"

def test_analyze():
    print("1. Sending Analyze Request...")
    try:
        with open("sample_contract.txt", "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        print("sample_contract.txt not found, using default text")
        content = "Software Services Agreement. Payment due in 30 days."

    payload = {
        "role": "vendor",
        "text": content
    }
    
    try:
        print(f"   Payload Role: {payload['role']}")
        print(f"   Text Length: {len(payload['text'])}")
        
        r = requests.post(f"{API_URL}/analyze", json=payload)
        if not r.ok:
            print(f"   Request Failed: {r.status_code}")
            print(f"   Response: {r.text}")
        r.raise_for_status()
        
        data = r.json()
        print(f"   Success! ID: {data.get('id')}")
        return data.get('id')
    except Exception as e:
        print(f"   Exception: {e}")
        return None

def test_get(id):
    if not id:
        return
    print(f"\n2. Fetching Analysis {id}...")
    try:
        r = requests.get(f"{API_URL}/analysis/{id}")
        r.raise_for_status()
        data = r.json()
        print(f"   Success! Got analysis for role: {data.get('role')}")
        print(f"   Summary: {data.get('summary')[:50]}...")
        print(f"   Missing Clauses (Type Check): {type(data.get('missing_clauses'))} - {data.get('missing_clauses')}")
    except Exception as e:
        print(f"   Failed to GET: {e}")
        if 'r' in locals():
            print(f"   Response: {r.text}")

if __name__ == "__main__":
    id = test_analyze()
    if id:
        test_get(id)
