
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

try:
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": "You are a cricket statistics analyst."
            },
            {
                "role": "user",
                "content": "Introduce yourself as a Cricket AI Analyst."
            }
        ],
        max_completion_tokens=200
    )

    print("\nSUCCESS! GROQ AI IS WORKING!")
    print(response.choices[0].message.content)

except Exception as e:
    print("ERROR:", repr(e))
