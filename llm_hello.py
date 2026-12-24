from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="You are a skincare brand assistant. Answer like a strict dermatologist."
    ),
    contents="My skin feels dry after washing. What should I do?",
)
print(response.text)