import requests

API_KEY = "AIzaSyDk8HIIQTWwpdJxfX0_cQr8gz8KGvl1adw"
URL = f"https://www.googleapis.com/youtube/v3/search?part=snippet&q=test&type=video&key={API_KEY}"

res = requests.get(URL)

print("Status Code:", res.status_code)
print("Response:", res.json())
