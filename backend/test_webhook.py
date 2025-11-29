#!/usr/bin/env python
"""
Test webhook endpoint directly
"""
import requests
import json

# Test data in the format expected by WebhookPayload schema
test_message = {
    "text": "Hello HyperHuman AI! Please help me schedule a meeting for tomorrow.",
    "sender_email": "testuser@example.com",
    "sender_id": "test_sender_123",
    "chat_id": "test_chat_123",
    "timestamp": 1732812185000,  # Current timestamp in milliseconds
    "target_user_id": "test_user_123"
}

# Test the webhook
url = "https://backend-6v3zwpwfh-8t6q2i4rkeudgjws-projects.vercel.app/cliq/webhook?secret=demo_secret_123"

print(f"Testing webhook: {url}")
print(f"Test data: {json.dumps(test_message, indent=2)}")

try:
    # Also add the header for extra security
    headers = {
        "X-ZOHO-SECRET": "demo_secret_123",
        "Content-Type": "application/json"
    }
    response = requests.post(url, json=test_message, headers=headers, timeout=30)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    print(f"Response Body: {response.text}")
    
    if response.status_code == 200:
        print("✅ Webhook is working!")
    else:
        print("❌ Webhook failed!")
        
except Exception as e:
    print(f"❌ Error: {e}")