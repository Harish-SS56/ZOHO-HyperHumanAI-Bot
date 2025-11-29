import requests
import json

API_KEY = "AIzaSyDk8HIIQTWwpdJxfX0_cQr8gz8KGvl1adw"

# Test Gemini API - try different models
models = ["gemini-1.5-flash", "gemini-1.5-pro", "gemini-pro"]

for model in models:
    print(f"\nTrying model: {model}")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={API_KEY}"

    payload = {
        "contents": [{
            "parts": [{"text": "Say 'Hello, I am working!' in one sentence."}]
        }]
    }
    
    res = requests.post(url, json=payload)
    
    print(f"Status Code: {res.status_code}")
    if res.status_code == 200:
        print(f"✅ SUCCESS! Model {model} is working!")
        response_data = res.json()
        print("Response:", response_data["candidates"][0]["content"]["parts"][0]["text"])
        print(f"\n🎉 USE THIS MODEL: {model}")
        break
    else:
        print(f"❌ Failed: {res.json().get('error', {}).get('message', 'Unknown error')}")
