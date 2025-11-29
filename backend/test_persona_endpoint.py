import requests

# Test the persona endpoint with the token
url = "https://backend-nxrxyw6u8-8t6q2i4rkeudgjws-projects.vercel.app/api/1001/persona"

headers = {
    "Authorization": "Bearer secret",
    "Content-Type": "application/json"
}

# Test GET
print("Testing GET...")
response = requests.get(url, headers=headers)
print(f"Status: {response.status_code}")
print(f"Response: {response.text}")
print()

# Test POST
print("Testing POST...")
data = {
    "persona": {
        "tone": "enthusiastic",
        "allowed_actions": ["auto_reply", "create_task"],
        "escalate_from": [],
        "escalate_words": ["urgent"],
        "auto_reply_max_length": 400,
        "dnd": False
    },
    "opt_in": True
}

response = requests.post(url, json=data, headers=headers)
print(f"Status: {response.status_code}")
print(f"Response: {response.text}")
