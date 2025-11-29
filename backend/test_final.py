#!/usr/bin/env python
"""
Final webhook test with current ngrok URL
"""
import requests
import json

# Test data that matches the WebhookPayload schema
test_message = {
    "sender_id": "test_user_123",
    "sender_email": "test@example.com",
    "target_user_id": "your_user_id",
    "text": "Hello HyperHuman AI! Can you help me create a task?",
    "chat_id": "test_chat_123",
    "timestamp": 1732870000000
}

# Try different possible ngrok URLs based on the partial we saw
possible_urls = [
    "https://529de871767.ngrok-free.app/cliq/webhook?secret=demo_secret_123",
    "https://529de8717674.ngrok-free.app/cliq/webhook?secret=demo_secret_123", 
    "https://529de8717675.ngrok-free.app/cliq/webhook?secret=demo_secret_123"
]

headers = {
    "X-ZOHO-SECRET": "demo_secret_123",
    "Content-Type": "application/json"
}

for url in possible_urls:
    print(f"\n🔗 Testing webhook: {url}")
    try:
        response = requests.post(url, json=test_message, headers=headers, timeout=10)
        print(f"✅ Status: {response.status_code}")
        print(f"📝 Response: {response.text}")
        if response.status_code == 200:
            print(f"🎉 WORKING WEBHOOK URL: {url}")
            break
    except Exception as e:
        print(f"❌ Error: {e}")

print(f"\n📋 Test data sent:")
print(json.dumps(test_message, indent=2))