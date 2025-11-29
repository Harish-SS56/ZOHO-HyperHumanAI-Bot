#!/usr/bin/env python
"""
Test available routes on local server
"""
import requests

# Test the root endpoint
url = "http://localhost:8005/"
print(f"Testing root endpoint: {url}")

try:
    response = requests.get(url, timeout=10)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")

# Test the docs endpoint
url = "http://localhost:8005/docs"
print(f"\nTesting docs endpoint: {url}")

try:
    response = requests.get(url, timeout=10)
    print(f"Status Code: {response.status_code}")
    print(f"Response length: {len(response.text)} chars")
except Exception as e:
    print(f"Error: {e}")

# Test webhook endpoint with GET
url = "http://localhost:8005/webhook/zoho"
print(f"\nTesting webhook endpoint (GET): {url}")

try:
    response = requests.get(url, timeout=10)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")