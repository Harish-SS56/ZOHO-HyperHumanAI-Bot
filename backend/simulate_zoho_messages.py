#!/usr/bin/env python3
"""
Simple Zoho Cliq Webhook Test
Send this to your webhook endpoint to simulate messages from Zoho Cliq
"""
import requests
import json
import time

# Your backend webhook URL
WEBHOOK_URL = "http://127.0.0.1:8003/cliq/webhook?secret=demo_secret_123"

def send_test_message(message_text, sender_name="TestUser"):
    """Send a test message to your AI"""
    
    # Simulate Zoho Cliq webhook payload
    webhook_data = {
        "text": message_text,
        "sender_email": f"{sender_name.lower()}@company.com",
        "sender_id": sender_name.lower(),
        "chat_id": f"chat_with_{sender_name.lower()}",
        "timestamp": int(time.time() * 1000),
        "target_user_id": "1001"  # Your user ID
    }
    
    print(f"🔔 Sending message to your AI:")
    print(f"   From: {sender_name}")
    print(f"   Message: '{message_text}'")
    print(f"   To: {WEBHOOK_URL}")
    
    try:
        response = requests.post(WEBHOOK_URL, json=webhook_data, timeout=10)
        
        if response.status_code == 200:
            print(f"   ✅ Message sent successfully!")
            print(f"   🤖 Your AI is now processing this message...")
            return True
        else:
            print(f"   ❌ Error: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        print(f"   ❌ Connection Error: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Zoho Cliq Message Simulator")
    print("=" * 50)
    
    # Test different types of messages
    test_messages = [
        ("Hey! Great job on the presentation yesterday! 👏", "Sarah"),
        ("Can you review the API docs by Friday? It's urgent!", "Boss"),
        ("Thanks for helping with the deployment issue", "DevTeam"),
        ("What's the status of the project?", "Client"),
        ("ASAP: Production server is down, need help!", "DevOps"),
        ("Good morning! Hope you're having a great day 😊", "Friend")
    ]
    
    print("Sending test messages to your AI:")
    
    for i, (message, sender) in enumerate(test_messages, 1):
        print(f"\n📨 Test Message {i}:")
        success = send_test_message(message, sender)
        
        if success:
            print("   ⏳ Waiting 2 seconds before next message...")
            time.sleep(2)
        else:
            print("   ⚠️ Skipping remaining messages due to error")
            break
    
    print(f"\n🎉 Testing complete!")
    print(f"📊 Check your dashboard at: http://localhost:3000")
    print(f"   - Go to 'Drafts' to see AI-generated replies")
    print(f"   - Go to 'Tasks' to see auto-created tasks")
    print(f"   - Go to 'Brain Context' to see AI analysis")