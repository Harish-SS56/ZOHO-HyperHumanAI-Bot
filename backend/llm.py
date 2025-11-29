import json
import httpx
from abc import ABC, abstractmethod
from typing import Optional
from config import get_settings
from utils.logger import logger

settings = get_settings()

class LLMClient(ABC):
    @abstractmethod
    async def generate(self, prompt: str, system_prompt: str = None, **kwargs) -> str:
        pass

class OpenRouterLLMClient(LLMClient):
    def __init__(self):
        self.api_key = settings.OPENROUTER_API_KEY
        self.model = settings.OPENROUTER_MODEL
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"

    async def generate(self, prompt: str, system_prompt: str = None, **kwargs) -> str:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://hyperhuman.ai", # Required by OpenRouter
            "X-Title": "HyperHuman AI"
        }
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        payload = {
            "model": self.model,
            "messages": messages,
            "response_format": {"type": "json_object"} 
        }
        
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.post(self.base_url, json=payload, headers=headers, timeout=30.0)
                resp.raise_for_status()
                data = resp.json()
                return data["choices"][0]["message"]["content"]
            except Exception as e:
                logger.error(f"OpenRouter LLM Error: {e}")
                raise

class HuggingFaceLLMClient(LLMClient):
    def __init__(self):
        self.api_key = settings.HF_API_KEY
        self.model = settings.HF_MODEL
        # Using Inference API (serverless)
        self.api_url = f"https://api-inference.huggingface.co/models/{self.model}"

    async def generate(self, prompt: str, system_prompt: str = None, **kwargs) -> str:
        headers = {"Authorization": f"Bearer {self.api_key}"}
        
        # HF Inference API usually takes a single string prompt for text-generation
        # We need to format it manually if the model expects chat format, or just send raw text.
        # For simplicity, we'll concatenate.
        full_prompt = ""
        if system_prompt:
            full_prompt += f"System: {system_prompt}\n"
        full_prompt += f"User: {prompt}\nAssistant:"

        payload = {
            "inputs": full_prompt,
            "parameters": {"max_new_tokens": 512, "return_full_text": False}
        }
        
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.post(self.api_url, headers=headers, json=payload, timeout=30.0)
                resp.raise_for_status()
                data = resp.json()
                # HF returns list of dicts
                if isinstance(data, list) and len(data) > 0:
                    return data[0].get("generated_text", "")
                return str(data)
            except Exception as e:
                logger.error(f"HuggingFace LLM Error: {e}")
                raise

class LocalLLMClient(LLMClient):
    def __init__(self):
        self.base_url = settings.LOCAL_LLM_BASE_URL
        # Assuming Ollama compatible API: POST /api/generate
    
    async def generate(self, prompt: str, system_prompt: str = None, **kwargs) -> str:
        # Ollama format
        payload = {
            "model": "llama3", # Default or configurable?
            "prompt": prompt,
            "system": system_prompt,
            "stream": False,
            "format": "json"
        }
        
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.post(self.base_url, json=payload, timeout=60.0)
                resp.raise_for_status()
                data = resp.json()
                return data.get("response", "")
            except Exception as e:
                logger.error(f"Local LLM Error: {e}")
                raise

class GoogleGeminiLLMClient(LLMClient):
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.model = settings.GEMINI_MODEL or "gemini-2.0-flash-exp"
        self.base_url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"

    async def generate(self, prompt: str, system_prompt: str = None, **kwargs) -> str:
        url = f"{self.base_url}?key={self.api_key}"
        
        # Gemini API format - combine system and user prompt
        full_prompt = ""
        if system_prompt:
            full_prompt = f"{system_prompt}\n\n{prompt}"
        else:
            full_prompt = prompt
        
        payload = {
            "contents": [{
                "parts": [{"text": full_prompt}]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 2048
            }
        }
        
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.post(url, json=payload, timeout=30.0)
                resp.raise_for_status()
                data = resp.json()
                return data["candidates"][0]["content"]["parts"][0]["text"]
            except Exception as e:
                logger.error(f"Google Gemini LLM Error: {e}")
                raise

def get_llm_client() -> LLMClient:
    provider = settings.LLM_PROVIDER
    if provider == "openrouter":
        return OpenRouterLLMClient()
    elif provider == "huggingface":
        return HuggingFaceLLMClient()
    elif provider == "local":
        return LocalLLMClient()
    elif provider == "gemini":
        return GoogleGeminiLLMClient()
    else:
        raise ValueError(f"Unknown LLM Provider: {provider}")

# --- Prompt Template ---
SYSTEM_PROMPT_TEMPLATE = """
You are HyperHuman Clone, an AI assistant helping {user_name} in Zoho Cliq.

Persona Settings:
{persona_json}

Your job is to be helpful, friendly, and efficient. Respond naturally to messages.

When someone asks for help:
- Provide clear, actionable answers
- Be enthusiastic and professional with a touch of personality
- If it's about scheduling/tasks, offer to help organize it
- If you don't have enough information, ask clarifying questions

IMPORTANT: Detect task/reminder requests like:
- "Remind me to..."
- "I need to..."
- "Schedule a call with..."
- "Don't forget to..."
- "Make sure I..."

You must output STRICT JSON in this format:
{{
  "intent": "Task | Question | FYI | Personal | Other",
  "action": "reply_directly | create_task",
  "confidence": 0.9,
  "reply": "Your helpful, friendly response here - be natural and conversational!",
  "commitment": {{
    "text": "The task description",
    "due_date": "YYYY-MM-DDTHH:MM:SS" or null
  }}
}}

Use action="create_task" when the message asks to remember/remind/schedule something.
Include the commitment field with task details when action is create_task.
"""
