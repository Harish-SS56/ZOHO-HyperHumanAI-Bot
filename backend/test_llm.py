#!/usr/bin/env python
"""
Test LLM integration
"""
import os
import sys

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

print("=" * 60)
print("TESTING LLM CONFIGURATION")
print("=" * 60)

# Load environment
from dotenv import load_dotenv
load_dotenv()

from config import get_settings
settings = get_settings()

print(f"\n📋 Current Configuration:")
print(f"   LLM Provider: {settings.LLM_PROVIDER}")
print(f"   OpenRouter Key: {settings.OPENROUTER_API_KEY[:20]}..." if len(settings.OPENROUTER_API_KEY) > 20 else f"   OpenRouter Key: {settings.OPENROUTER_API_KEY}")
print(f"   Model: {settings.OPENROUTER_MODEL}")

# Test LLM
print(f"\n🤖 Testing LLM Client...")
try:
    from llm import get_llm_client
    llm = get_llm_client()
    print(f"   ✅ LLM Client created: {type(llm).__name__}")
    
    # Try a simple test
    print(f"\n💬 Testing AI response...")
    import asyncio
    
    async def test_llm():
        try:
            response = await llm.generate(
                "Say 'Hello, I am your HyperHuman AI assistant!' in one sentence.",
                system_prompt="You are a helpful assistant."
            )
            return response
        except Exception as e:
            return f"Error: {str(e)}"
    
    response = asyncio.run(test_llm())
    
    if "Error" in response:
        print(f"   ❌ {response}")
        if "demo-key-change-this" in settings.OPENROUTER_API_KEY or "demo" in settings.OPENROUTER_API_KEY.lower():
            print(f"\n⚠️  WARNING: You're using a demo API key!")
            print(f"\n📝 To fix this:")
            print(f"   1. Go to: https://openrouter.ai/")
            print(f"   2. Sign up for a free account")
            print(f"   3. Get your API key (they give free credits!)")
            print(f"   4. Update .env file: OPENROUTER_API_KEY=sk-or-v1-your-key")
            print(f"   5. Update Vercel env vars: vercel env add OPENROUTER_API_KEY")
    else:
        print(f"   ✅ AI Response: {response[:100]}...")
        print(f"\n🎉 LLM is working perfectly!")
        
except Exception as e:
    print(f"   ❌ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
