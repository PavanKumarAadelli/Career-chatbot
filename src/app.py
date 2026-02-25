# src/app.py
import streamlit as st
from model import get_response

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="CareerCompass Advisor",
    page_icon="💼",
    layout="centered"
)

# --- 2. SESSION STATE (MEMORY MANAGEMENT) ---
# We need to store the chat history in Streamlit's session state
# 'messages' is for the UI display
# 'gemini_history' is the format required by the Gemini API
if "messages" not in st.session_state:
    st.session_state.messages = []

if "gemini_history" not in st.session_state:
    st.session_state.gemini_history = []

# --- 3. SIDEBAR UI ---
with st.sidebar:
    st.title("💼 CareerCompass")
    st.info("Your AI-powered Career Guide.")
    st.markdown("""
    **How I can help:**
    - 📝 Resume Reviews
    - 🎤 Interview Prep
    - 🚀 Career Planning
    - 📚 Skill Suggestions
    """)
    
    # Clear Chat Button
    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.session_state.gemini_history = []
        st.rerun()

# --- 4. MAIN CHAT INTERFACE ---

# Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle new user input
if prompt := st.chat_input("Ask about your career path..."):
    # 1. Display User Message
    st.chat_message("user").markdown(prompt)
    
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 2. Get AI Response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Call the model logic
            response_text, updated_history = get_response(
                prompt, 
                st.session_state.gemini_history
            )
            
            st.markdown(response_text)
    
    # 3. Update Memory (Save the conversation)
    st.session_state.messages.append({"role": "assistant", "content": response_text})
    st.session_state.gemini_history = updated_history