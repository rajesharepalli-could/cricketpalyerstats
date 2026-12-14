import os
import requests
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GROQ_API_KEY")

print("API KEY FOUND:", bool(key))
print("KEY FORMAT OK:", bool(key and key.startswith("gsk_")))

if key:
    try:
        r = requests.get(
            "https://api.groq.com/openai/v1/models",
            headers={"Authorization": f"Bearer {key}"},
            timeout=20
        )
        print("HTTP STATUS:", r.status_code)
        print("RESPONSE:", r.text[:1000])
    except Exception as e:
        print("CONNECTION ERROR:", repr(e))