import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load Key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

print("Fetching available models...")
try:
    for m in genai.list_models():
        # We only want models that support generating text (chat)
        if 'generateContent' in m.supported_generation_methods:
            print(f"Model Name: {m.name}")
except Exception as e:
    print(f"Error: {e}")