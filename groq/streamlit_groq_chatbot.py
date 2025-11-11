import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    st.error("GROQ_API_KEY not found. Please set it in your environment or .env file.")
    st.stop()

# Model configuration
MODEL_NAME = "llama-3.1-8b-instant"

# UI
st.set_page_config(page_title="Athithyaraagul's Chatbot", layout="wide")
st.title("Groq LLaMA Chatbot")
st.caption("Powered by Groq API — Streaming responses via llama-3.1-8b-instant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Helpers
def get_groq_client():
    """Initialize Groq client (reads API key from environment)."""
    return Groq()

def stream_groq_response(prompt: str):
    """Stream model output live to UI."""
    client = get_groq_client()

    # Create streaming chat completion
    completion = client.chat.completions.create(
        model=MODEL_NAME,
        messages=st.session_state.messages + [{"role": "user", "content": prompt}],
        temperature=1,
        max_completion_tokens=1024,
        top_p=1,
        stream=True,
        stop=None,
    )

    # Livestream tokens
    response_placeholder = st.empty()
    response_text = ""

    for chunk in completion:
        delta = chunk.choices[0].delta.content or ""
        response_text += delta
        response_placeholder.markdown(response_text + "|")

    response_placeholder.markdown(response_text)
    return response_text

# Chat UI

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input box
prompt = st.chat_input("Type your message here...")

if prompt:
    # Show user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Model streaming response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = stream_groq_response(prompt)

    # Save response
    st.session_state.messages.append({"role": "assistant", "content": response})

# Sidebar
st.sidebar.title("Settings")

def _clear_conversation():
    """Reset stored messages and mark app for rerun safely."""
    st.session_state.messages = []
    st.session_state.user_input = ""
    # Set a flag instead of calling st.rerun() directly
    st.session_state._should_rerun = True

st.sidebar.button("Clear Conversation", on_click=_clear_conversation, key="clear_conversation_btn")

if st.session_state.get("_should_rerun"):
    st.session_state._should_rerun = False
    st.rerun()