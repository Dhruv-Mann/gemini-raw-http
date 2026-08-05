import os
import requests
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found!")

URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

HEADERS = {
    "Content-Type" : "application/json"
}

PAYLOAD = {
    "contents": [
        {
            "parts": [
                {"text": "explain restAPI in one sentence"}
            ]
        }
    ]
}

def make_raw_call():
    response = requests.post(URL ,headers = HEADERS, json= PAYLOAD, timeout= 10)
    if response.status_code != 200:
        print(f"Error Status Code: {response.status_code}")
        print(f"Error details: {response.text}")
        return
    data = response.json()

    generated_text = data["candidates"][0]["content"]["parts"][0]["text"]

    print("-----Gemini response------\n")
    print(generated_text)
    print("----------------")

if __name__ == "__main__":
    make_raw_call()
