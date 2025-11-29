import requests
import json

# Test the webhook endpoint locally
url = "http://localhost:8000/cliq/webhook?secret=demo_secret_123"

payload = {
    "text": "Create a task to follow up with new leads.",
    "sender_id": "zoho_user",
    "sender": {
        "id": "zoho_user",
        "email": "test@zoho.com"
    },
    "chat": {
        "id": "test_chat"
    },
    "timestamp": 1234567890
}

print("Sending request to:", url)
print("Payload:", json.dumps(payload, indent=2))

try:
    response = requests.post(url, json=payload, timeout=30)
    print("\nStatus Code:", response.status_code)
    print("Response:", response.json())
except Exception as e:
    print("Error:", e)
