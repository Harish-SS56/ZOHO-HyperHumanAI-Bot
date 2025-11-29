"""
Test to simulate a real Zoho webhook and see what happens
"""
import requests
import json

# Your Vercel backend URL
WEBHOOK_URL = "https://backend-e3wfxg0ys-8t6q2i4rkeudgjws-projects.vercel.app/cliq/webhook?secret=demo_secret_123"

# Zoho Cliq webhook payload format (from their docs)
# When a user sends a message to your bot, Zoho sends this structure
zoho_payload = {
    "text": "Hello! Can you help me schedule a meeting?",
    "sender_email": "yourname@example.com",
    "sender_id": "12345",  # Your Zoho user ID
    "chat_id": "CT_1234567890",  # Chat ID from Zoho
    "timestamp": 1732870800000,
    "target_user_id": "1001"  # This should match your persona user_id
}

headers = {
    "X-ZOHO-SECRET": "demo_secret_123",
    "Content-Type": "application/json"
}

print("=" * 60)
print("TESTING FULL WEBHOOK FLOW")
print("=" * 60)
print(f"\n📤 Sending to: {WEBHOOK_URL}")
print(f"\n📦 Payload:")
print(json.dumps(zoho_payload, indent=2))

try:
    response = requests.post(WEBHOOK_URL, json=zoho_payload, headers=headers, timeout=30)
    
    print(f"\n📊 Status Code: {response.status_code}")
    print(f"📝 Response: {response.text}")
    
    if response.status_code == 200:
        print("\n✅ Webhook accepted!")
        print("\n⏳ Now check:")
        print("  1. Database for new message")
        print("  2. Dashboard for new draft/task")
        print("  3. Vercel logs: vercel logs")
    else:
        print(f"\n❌ Webhook failed!")
        
except Exception as e:
    print(f"\n❌ Error: {e}")

print("\n" + "=" * 60)
print("IMPORTANT: Your persona opt_in must be TRUE!")
print("Go to http://localhost:3000/persona and enable 'Activate Clone'")
print("=" * 60)
