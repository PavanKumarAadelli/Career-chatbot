import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Fetch the API key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Check if key is missing
if not GOOGLE_API_KEY:
    raise ValueError("API Key not found. Check your .env file.")