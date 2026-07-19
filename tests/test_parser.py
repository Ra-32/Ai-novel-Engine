import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={api_key}"

payload = {
    "contents": [{
        "role": "user",
        "parts": [{"text": "Say 'Hello, World!'"}]
    }]
}

response = requests.post(url, json=payload)
print(response.json())