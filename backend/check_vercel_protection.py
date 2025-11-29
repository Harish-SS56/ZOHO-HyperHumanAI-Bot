#!/usr/bin/env python
"""
Quick test to check if Vercel protection is disabled
"""
import requests
import json

print("=" * 60)
print("TESTING VERCEL WEBHOOK - After Disabling Protection")
print("=" * 60)

# Vercel webhook URL
url = "https://backend-6v3zwpwfh-8t6q2i4rkeudgjws-projects.vercel.app/cliq/webhook?secret=demo_secret_123"

# Test payload
test_message = {
    "text": "Hello HyperHuman AI! This is a test.",
    "sender_email": "testuser@example.com",
    "sender_id": "test_sender_123",
    "chat_id": "test_chat_123",
    "timestamp": 1732870800000,
    "target_user_id": "test_user_123"
}

headers = {
    "X-ZOHO-SECRET": "demo_secret_123",
    "Content-Type": "application/json"
}

print(f"\n🔗 Testing URL: {url}")
print(f"📦 Payload: {json.dumps(test_message, indent=2)}")
print("\n⏳ Sending request...")

try:
    response = requests.post(url, json=test_message, headers=headers, timeout=30)
    
    print(f"\n📊 Status Code: {response.status_code}")
    print(f"📝 Response: {response.text}")
    
    if response.status_code == 200:
        print("\n✅ SUCCESS! Webhook is working!")
        print("🎉 Protection has been disabled successfully!")
        print("\n📋 Next steps:")
        print("1. Start your frontend: cd ../frontend && npm run dev")
        print("2. Configure Zoho bot with this webhook URL")
        print("3. Send test messages to your bot")
    elif response.status_code == 401:
        print("\n❌ STILL PROTECTED! Protection is still enabled.")
        print("\n📋 Please:")
        print("1. Go to Vercel dashboard")
        print("2. Navigate to Settings > Deployment Protection")
        print("3. Disable 'Vercel Authentication'")
        print("4. Run this test again")
    else:
        print(f"\n⚠️ Unexpected status code: {response.status_code}")
        print("Check the response above for details")
        
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\nPlease check:")
    print("1. Internet connection")
    print("2. Vercel deployment is running")
    print("3. URL is correct")

print("\n" + "=" * 60)
