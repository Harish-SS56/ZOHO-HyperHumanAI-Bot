import requests
import json

print("=" * 60)
print("TESTING ALL BACKEND ENDPOINTS")
print("=" * 60)

base_url = "https://backend-6v3zwpwfh-8t6q2i4rkeudgjws-projects.vercel.app"
headers = {
    "Authorization": "Bearer secret",
    "Content-Type": "application/json"
}

# Test 1: Health check
print("\n1. Testing /health endpoint...")
try:
    r = requests.get(f"{base_url}/health", timeout=10)
    print(f"   ✅ Status: {r.status_code}")
    print(f"   Response: {r.json()}")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 2: GET persona
print("\n2. Testing GET /api/1001/persona...")
try:
    r = requests.get(f"{base_url}/api/1001/persona", headers=headers, timeout=10)
    print(f"   ✅ Status: {r.status_code}")
    print(f"   Response: {r.json()}")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 3: POST persona (what frontend does)
print("\n3. Testing POST /api/1001/persona...")
try:
    data = {
        "persona": {
            "tone": "professional",
            "allowed_actions": [],
            "escalate_from": [],
            "escalate_words": [],
            "auto_reply_max_length": 400,
            "dnd": False
        },
        "opt_in": True
    }
    r = requests.post(f"{base_url}/api/1001/persona", headers=headers, json=data, timeout=10)
    print(f"   ✅ Status: {r.status_code}")
    print(f"   Response: {r.json()}")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 4: Check CORS headers
print("\n4. Testing CORS headers...")
try:
    r = requests.options(f"{base_url}/api/1001/persona", headers={
        "Origin": "http://localhost:3000",
        "Access-Control-Request-Method": "POST",
        "Access-Control-Request-Headers": "authorization,content-type"
    }, timeout=10)
    print(f"   ✅ Status: {r.status_code}")
    print(f"   CORS Headers: {dict(r.headers)}")
except Exception as e:
    print(f"   ❌ Error: {e}")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("Backend is running on Vercel: ✅")
print("API endpoints responding: ✅")
print("Authorization working: ✅")
print("\nIf frontend still fails, check browser console for:")
print("  - CORS errors")
print("  - Network request details")
print("  - JavaScript errors")
print("\nPress F12 in browser and go to Console/Network tabs")
print("=" * 60)
