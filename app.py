import os
import streamlit as st
from dotenv import load_dotenv
from mistralai.client import Mistral
import numpy as np 

# -----------------------------
# Configuration
# -----------------------------
load_dotenv()

api_key = os.getenv("MISTRAL_API_KEY")

if not api_key:
    st.error("MISTRAL_API_KEY is missing. Please check your .env file.")
    st.stop()

client = Mistral(api_key=api_key)

MODEL_NAME = "mistral-large-latest"

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Nova AI",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.block-container {
    max-width: 1000px;
    padding-top: 2rem;
}

[data-testid="stSidebar"] {
    border-right: 1px solid #e5e7eb;
}

.title {
    font-size: 42px;
    font-weight: 700;
    text-align: center;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #6b7280;
    margin-bottom: 35px;
}

.chat-user {
    background-color: #f1f5f9;
    padding: 12px 16px;
    border-radius: 14px;
    margin: 8px 0;
}

.chat-ai {
    background-color: #ffffff;
    border: 1px solid #e5e7eb;
    padding: 12px 16px;
    border-radius: 14px;
    margin: 8px 0 20px 0;
}

.footer {
    text-align: center;
    color: #9ca3af;
    font-size: 13px;
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Session State
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.title("⚙️ Nova AI")

    st.markdown("### Settings")

    st.write("**Model**")
    st.code(MODEL_NAME)

    st.divider()

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.markdown("""
    **About**

    Nova AI is a conversational AI assistant
    powered by the Mistral Large Language Model.

    **Features**
    - 💬 Conversational AI
    - 🧠 Chat Memory
    - ⚡ Fast Responses
    - 🔐 Secure API Key
    """)

# -----------------------------
# Header
# -----------------------------
st.markdown(
    '<div class="title">🤖 Nova AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your intelligent AI assistant powered by Mistral'
    '</div>',
    unsafe_allow_html=True
)

# -----------------------------
# Welcome Screen
# -----------------------------
if not st.session_state.messages:

    st.info(
        "👋 Welcome! Ask Nova anything — "
        "coding, learning, ideas, explanations and more."
    )

# -----------------------------
# Display Chat History
# -----------------------------
for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):
        st.markdown(message["content"])

# -----------------------------
# User Input
# -----------------------------
user_input = st.chat_input(
    "Message Nova AI..."
)

if user_input:

    # Add user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # System prompt
    system_prompt = {
        "role": "system",
        "content": """
        You are Nova AI, a helpful, intelligent and professional
        AI assistant.

        Give clear, accurate and concise answers.
        Explain technical concepts in a beginner-friendly way.
        Use examples when useful.
        """
    }

    # Combine system prompt + conversation
    messages = [
        system_prompt
    ] + st.session_state.messages

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("Nova is thinking..."):

            try:

                response = client.chat.complete(
                    model=MODEL_NAME,
                    messages=messages
                )

                answer = (
                    response
                    .choices[0]
                    .message
                    .content
                )

                st.markdown(answer)

                # Save AI response
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            except Exception as e:

                st.error(
                    "Something went wrong while "
                    "generating the response."
                )

                st.caption(str(e))

# -----------------------------
# Footer
# -----------------------------
st.markdown(
    '<div class="footer">'
    'Built with Python • Streamlit • Mistral AI'
    '</div>',
    unsafe_allow_html=True
)