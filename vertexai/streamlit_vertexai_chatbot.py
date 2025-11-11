import streamlit as st
import vertexai
from vertexai.generative_models import GenerativeModel, GenerationConfig
import re

st.set_page_config(page_title="Athithyaraagul's Chatbot", layout="wide")

PROJECT_ID = "quiet-odyssey-474504-a9"
LOCATION = "us-central1"
MODEL_NAME = "gemini-2.5-flash"

vertexai.init(project=PROJECT_ID, location=LOCATION)

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.3)
    max_output_tokens = st.number_input("Max output tokens", 256, 4096, 1024)
    system_prompt = st.text_area(
        "System prompt (bot persona)",
        "You are a helpful and concise AI assistant."
    )
    if st.button("Clear Conversation"):
        st.session_state.messages = []

# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Model Setup
if "model" not in st.session_state:
    st.session_state.model = GenerativeModel(MODEL_NAME)

# Chat UI
st.title("Vertex AI Gemini Chatbot")
st.caption("Powered by Vertex AI — gemini-2.5-flash")

# Display previous messages
for msg in st.session_state.messages:
    role = "assistant" if msg["role"] == "model" else "user"
    with st.chat_message(role):
        if msg["role"] == "model" and msg["content"].strip().startswith("```"):
            lang_match = re.match(r"```(\w+)?", msg["content"].strip().split("\n")[0])
            lang = lang_match.group(1) if lang_match else ""
            code_content = "\n".join(msg["content"].strip().split("\n")[1:-1])
            st.code(code_content, language=lang)
        else:
            st.markdown(msg["content"])

# User Input
if prompt := st.chat_input("Type your message here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            full_prompt = f"{system_prompt}\n\nUser: {prompt}\nAssistant:"
            config = GenerationConfig(
                temperature=temperature,
                max_output_tokens=max_output_tokens,
            )
            response = st.session_state.model.generate_content(full_prompt, generation_config=config)
            response_text = response.candidates[0].content.parts[0].text.strip()

            # Detect if it’s a code block or markdown
            if response_text.startswith("```"):
                lang_match = re.match(r"```(\w+)?", response_text.split("\n")[0])
                lang = lang_match.group(1) if lang_match else ""
                code_content = "\n".join(response_text.split("\n")[1:-1])
                st.code(code_content, language=lang)
            else:
                st.markdown(response_text)

    st.session_state.messages.append({"role": "model", "content": response_text})