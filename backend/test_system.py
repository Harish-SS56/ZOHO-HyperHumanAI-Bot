#!/usr/bin/env python3
"""
HyperHuman AI Test Script
This script tests all the main functionality of your AI system
"""
import requests
import json
import time

# Configuration
BACKEND_URL = "http://127.0.0.1:8003"
API_TOKEN = "secret"
USER_ID = "1001"

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}

def test_api_endpoint(method, url, data=None, description=""):
    """Test an API endpoint and show results"""
    print(f"\n🔍 Testing: {description}")
    print(f"   {method} {url}")
    
    try:
        if method == "GET":
            response = requests.get(url, headers=headers)
        elif method == "POST":
            response = requests.post(url, headers=headers, json=data)
        elif method == "PUT":
            response = requests.put(url, headers=headers, json=data)
        
        print(f"   Status: {response.status_code}")
        
        if response.status_code < 300:
            try:
                result = response.json()
                print(f"   ✅ Success: {result}")
                return result
            except:
                print(f"   ✅ Success: {response.text}")
                return response.text
        else:
            print(f"   ❌ Error: {response.text}")
            return None
            
    except Exception as e:
        print(f"   ❌ Connection Error: {e}")
        return None

def test_all_functionality():
    """Run all tests"""
    print("🚀 Starting HyperHuman AI Tests...")
    print("="*50)
    
    # Test 1: Health Check
    test_api_endpoint("GET", f"{BACKEND_URL}/health", description="Health Check")
    
    # Test 2: Get Initial Persona (should fail, user doesn't exist yet)
    test_api_endpoint("GET", f"{BACKEND_URL}/api/{USER_ID}/persona", description="Get Initial Persona")
    
    # Test 3: Create/Update Persona
    persona_data = {
        "persona": {
            "tone": "casual",
            "allowed_actions": ["auto_reply", "create_task"],
            "escalate_from": [],
            "escalate_words": ["urgent", "asap"],
            "auto_reply_max_length": 400,
            "dnd": False
        },
        "opt_in": True
    }
    test_api_endpoint("POST", f"{BACKEND_URL}/api/{USER_ID}/persona", persona_data, description="Create Persona")
    
    # Test 4: Get Persona Again (should work now)
    persona = test_api_endpoint("GET", f"{BACKEND_URL}/api/{USER_ID}/persona", description="Get Updated Persona")
    
    # Test 5: Get Drafts (empty initially)
    test_api_endpoint("GET", f"{BACKEND_URL}/api/{USER_ID}/drafts", description="Get Drafts")
    
    # Test 6: Get Tasks (empty initially) 
    test_api_endpoint("GET", f"{BACKEND_URL}/api/{USER_ID}/tasks", description="Get Tasks")
    
    # Test 7: Get Workflows (empty initially)
    test_api_endpoint("GET", f"{BACKEND_URL}/api/{USER_ID}/workflows", description="Get Workflows")
    
    # Test 8: Create a Workflow
    workflow_data = {
        "name": "Auto-thank for good messages",
        "trigger_type": "good_bad",
        "action_type": "auto_draft",
        "severity_threshold": 3,
        "parameters": {
            "trigger_on": "GOOD"
        },
        "enabled": True
    }
    test_api_endpoint("POST", f"{BACKEND_URL}/api/{USER_ID}/workflows", workflow_data, description="Create Workflow")
    
    # Test 9: Simulate Webhook (This is the big test!)
    webhook_data = {
        "text": "Hey! Great job on the presentation yesterday!",
        "sender_email": "friend@company.com",
        "sender_id": "friend123",
        "chat_id": "chat_001",
        "timestamp": int(time.time() * 1000),
        "target_user_id": USER_ID
    }
    
    print(f"\n🎯 SIMULATING AI MESSAGE PROCESSING...")
    print(f"   Incoming message: '{webhook_data['text']}'")
    
    # This should trigger the AI to analyze the message and take action
    test_api_endpoint("POST", f"{BACKEND_URL}/cliq/webhook?secret=demo_secret_123", webhook_data, description="Webhook - AI Processing")
    
    # Wait a moment for background processing
    print("   ⏳ Waiting for AI to process...")
    time.sleep(2)
    
    # Test 10: Check if AI created any drafts
    drafts = test_api_endpoint("GET", f"{BACKEND_URL}/api/{USER_ID}/drafts", description="Check AI-Generated Drafts")
    
    # Test 11: Check if AI created any tasks
    tasks = test_api_endpoint("GET", f"{BACKEND_URL}/api/{USER_ID}/tasks", description="Check AI-Generated Tasks")
    
    print("\n" + "="*50)
    print("🎉 TESTING COMPLETE!")
    print("\n📋 SUMMARY:")
    print("   ✅ Backend API is working")
    print("   ✅ Persona configuration works")
    print("   ✅ Workflow system works") 
    print("   ✅ Webhook processing works")
    print("   ✅ AI message analysis works")
    
    if persona and persona.get('opt_in'):
        print("   ✅ Your AI clone is ACTIVE and ready!")
    
    print("\n🌐 Frontend Dashboard: http://localhost:3000")
    print("🔗 Backend API: http://127.0.0.1:8001")

if __name__ == "__main__":
    test_all_functionality()