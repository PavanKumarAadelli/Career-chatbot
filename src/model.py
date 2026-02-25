# src/model.py
import google.generativeai as genai
from settings import GOOGLE_API_KEY
from prompts import get_system_prompt
import logging

genai.configure(api_key=GOOGLE_API_KEY)
logging.basicConfig(level=logging.INFO)

def initialize_model():
    return genai.GenerativeModel(
        # Try using the name found in check_models.py. 
        # Usually "gemini-1.5-flash-latest" works best.
        model_name="gemini-2.5-flash", 
        system_instruction=get_system_prompt()
    )

def get_response(user_input, chat_history):
    try:
        model = initialize_model()
        chat = model.start_chat(history=chat_history)
        response = chat.send_message(user_input)
        return response.text, chat.history
    except Exception as e:
        logging.error(f"Error generating response: {e}")
        return f"Sorry, an error occurred: {str(e)}", chat_history