
import os
import uuid
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# ==========================================
# CONFIGURATION
# ==========================================

load_dotenv()

st.set_page_config(
    page_title="Nova AI | Intelligent Workspace",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

if not API_KEY:
    st.error("GROQ_API_KEY missing. Please configure your .env file.")
    st.stop()

client = Groq(api_key=API_KEY)

# ==========================================
# AI PERSONAS
# ==========================================

PERSONAS = {
    "Nova": (
        "You are Nova, an intelligent and helpful AI assistant. "
        "Give accurate, clear, friendly and useful answers. "
        "Explain difficult topics in beginner-friendly language."
    ),
    "Developer": (
        "You are an expert software developer. "
        "Help with Python, Java, JavaScript, APIs, databases and debugging. "
        "Write clean, maintainable code. Explain errors and solutions."
    ),
    "Teacher": (
        "You are a patient teacher. Explain concepts step by step "
        "with simple examples. Check understanding where appropriate."
    ),
    "Researcher": (
        "You are a professional research assistant. "
        "Structure answers logically, distinguish facts from assumptions "
        "and explain technical subjects in depth."
    ),
    "Writer": (
        "You are a professional writer. Help create polished, "
        "natural and engaging emails, documents, articles and content."
    ),
    "Career Coach": (
        "You are an experienced career coach. Help with resumes, "
        "interviews, job applications, career planning and communication. "
        "Keep advice practical and honest."
    )
}

# ==========================================
# SESSION STATE
# ==========================================

if "chats" not in st.session_state:
    first_id = str(uuid.uuid4())
    st.session_state.chats = {
        first_id: {
            "title": "New Conversation",
            "messages": [],
            "created": datetime.now().strftime("%d %b %Y")
        }
    }
    st.session_state.active_chat = first_id

if "persona" not in st.session_state:
    st.session_state.persona = "Nova"

if "prompt_input" not in st.session_state:
    st.session_state.prompt_input = ""


def new_chat():
    chat_id = str(uuid.uuid4())

    st.session_state.chats[chat_id] = {
        "title": "New Conversation",
        "messages": [],
        "created": datetime.now().strftime("%d %b %Y")
    }

    st.session_state.active_chat = chat_id


# ==========================================
# PREMIUM UI
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, rgba(100, 65, 220, 0.13), transparent 35%),
        radial-gradient(ellipse at 90% 10%, rgba(35, 125, 230, 0.10), transparent 35%),
        #090b14;
    color: #f5f5ff;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}

[data-testid="stSidebar"] {
    background: #0d1020;
    border-right: 1px solid rgba(255,255,255,0.08);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

.nova-brand {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -1.2px;
    background: linear-gradient(90deg, #c4a7ff, #6f9cff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.nova-tagline {
    color: #858ba7;
    font-size: 12px;
    margin-top: -5px;
    margin-bottom: 25px;
}

.hero {
    text-align: center;
    padding: 65px 15px 35px 15px;
}

.hero-icon {
    display: inline-block;
    font-size: 38px;
    margin-bottom: 12px;
    padding: 15px 22px;
    border-radius: 22px;
    background: linear-gradient(135deg, #38216e, #172c60);
    border: 1px solid rgba(180,150,255,0.25);
    box-shadow: 0 0 50px rgba(110,75,230,0.20);
}

.hero h1 {
    font-size: clamp(35px, 5vw, 55px);
    font-weight: 800;
    letter-spacing: -2.5px;
    background: linear-gradient(90deg, #ffffff, #c6b4ff, #7eaeff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 8px;
}

.hero p {
    color: #9097b4;
    font-size: 15px;
}

.section-label {
    color: #8d94b1;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin: 25px 0 10px 0;
}

.feature-card {
    background: linear-gradient(145deg, rgba(30,34,60,0.85), rgba(17,20,37,0.9));
    border: 1px solid rgba(155,145,255,0.13);
    border-radius: 17px;
    padding: 18px;
    min-height: 115px;
    margin-bottom: 12px;
    transition: 0.2s ease;
}

.feature-card:hover {
    border-color: rgba(160,135,255,0.55);
    transform: translateY(-2px);
}

.feature-icon {
    font-size: 22px;
    margin-bottom: 9px;
}

.feature-title {
    color: #f4f2ff;
    font-size: 14px;
    font-weight: 700;
}

.feature-desc {
    color: #9299b3;
    font-size: 11px;
    margin-top: 5px;
}

[data-testid="stChatMessage"] {
    background: rgba(20,24,43,0.70);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 17px;
    padding: 15px;
    margin-bottom: 14px;
}

[data-testid="stChatInput"] {
    border: 1px solid rgba(160,140,255,0.35);
    border-radius: 17px;
    background: #15182a;
}

[data-testid="stChatInput"]:focus-within {
    border-color: #9879ff;
    box-shadow: 0 0 20px rgba(130,90,255,0.13);
}

.stButton > button {
    border-radius: 11px;
    border: 1px solid rgba(150,140,255,0.18);
    background: rgba(100,85,175,0.12);
    color: #e5e1ff;
    transition: 0.2s ease;
}

.stButton > button:hover {
    border-color: #9b85ff;
    background: rgba(120,95,210,0.24);
    color: white;
}

[data-testid="stSelectbox"] > div > div {
    background: #15182a;
    border-radius: 10px;
}

.footer {
    color: #69708c;
    font-size: 11px;
    text-align: center;
    padding-top: 35px;
}

hr {
    border-color: rgba(255,255,255,0.08);
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown('<div class="nova-brand">✦ NOVA AI</div>',
                unsafe_allow_html=True)

    st.markdown(
        '<div class="nova-tagline">YOUR PERSONAL AI WORKSPACE</div>',
        unsafe_allow_html=True
    )

    if st.button("＋  New Chat", use_container_width=True):
        new_chat()
        st.rerun()

    st.markdown("---")

    st.markdown("### ✨ AI Personality")

    selected_persona = st.selectbox(
        "Choose your assistant",
        list(PERSONAS.keys()),
        index=list(PERSONAS.keys()).index(st.session_state.persona)
    )

    st.session_state.persona = selected_persona

    st.markdown("---")

    st.markdown("### 💬 Recent Conversations")

    chat_items = list(st.session_state.chats.items())

    for chat_id, chat in reversed(chat_items):
        title = chat["title"]

        if len(title) > 25:
            title = title[:25] + "..."

        if st.button(
            f"💭  {title}",
            key=f"chat_{chat_id}",
            use_container_width=True
        ):
            st.session_state.active_chat = chat_id
            st.rerun()

    st.markdown("---")

    st.markdown("### ⚙️ Model Settings")

    st.caption("Active AI model")
    st.code(MODEL_NAME, language="text")

    st.caption("Powered by Groq API")

    if st.button("🗑️ Clear Current Chat", use_container_width=True):
        current = st.session_state.chats[st.session_state.active_chat]
        current["messages"] = []
        current["title"] = "New Conversation"
        st.rerun()

    st.markdown("---")

    st.markdown(
        "**About Nova**\n\n"
        "Nova is an AI workspace built with Python, "
        "Streamlit and Groq LLM technology."
    )

    st.caption("Nova AI • Version 2.0")


# ==========================================
# ACTIVE CHAT
# ==========================================

active_chat = st.session_state.chats[
    st.session_state.active_chat
]

messages = active_chat["messages"]


# ==========================================
# HEADER / WELCOME SCREEN
# ==========================================

if not messages:

    st.markdown("""
    <div class="hero">
        <div class="hero-icon">✦</div>
        <h1>Meet Nova AI</h1>
        <p>Your ideas deserve an intelligent partner.<br>
        Ask, create, explore and build something amazing.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-label">EXPLORE WHAT NOVA CAN DO</div>',
                unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    features = [
        ("💻", "Code Assistant", "Write, explain and debug code."),
        ("🧠", "Smart Learning", "Understand complex topics easily."),
        ("✍️", "Creative Writing", "Create content, emails and ideas."),
        ("🔬", "Research Partner", "Explore concepts and solve problems."),
        ("🚀", "Brainstorming", "Turn ideas into practical plans."),
        ("🎯", "Career Guidance", "Prepare for interviews and jobs.")
    ]

    for i, feature in enumerate(features):
        target_col = [col1, col2, col3][i % 3]

        with target_col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{feature[0]}</div>
                <div class="feature-title">{feature[1]}</div>
                <div class="feature-desc">{feature[2]}</div>
            </div>
            """, unsafe_allow_html=True)

else:

    st.markdown("### ✦ Nova Workspace")
    st.caption(f"Assistant: {st.session_state.persona}")


# ==========================================
# CHAT HISTORY
# ==========================================

for message in messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ==========================================
# DOWNLOAD CHAT
# ==========================================

if messages:

    export_text = "\n\n".join(
        f'{m["role"].upper()}:\n{m["content"]}'
        for m in messages
    )

    st.download_button(
        "⬇️ Export Conversation",
        data=export_text,
        file_name="nova_conversation.txt",
        mime="text/plain"
    )


# ==========================================
# USER INPUT
# ==========================================

user_input = st.chat_input("Message Nova AI...")

if user_input:

    messages.append({
        "role": "user",
        "content": user_input
    })

    if active_chat["title"] == "New Conversation":
        active_chat["title"] = user_input[:35]

    with st.chat_message("user"):
        st.markdown(user_input)

    system_prompt = {
        "role": "system",
        "content": PERSONAS[st.session_state.persona]
    }

    api_messages = [system_prompt] + messages

    with st.chat_message("assistant"):

        try:

            def response_stream():

                stream = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=api_messages,
                    temperature=0.7,
                    max_completion_tokens=2048,
                    stream=True
                )

                for chunk in stream:

                    content = chunk.choices[0].delta.content

                    if content:
                        yield content

            answer = st.write_stream(response_stream())

            messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:

            st.error("Nova couldn't generate a response.")

            st.caption(f"Error: {str(error)}")


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    BUILT WITH PYTHON · STREAMLIT · GROQ<br>
    NOVA AI — THINK BIGGER. BUILD SMARTER.
</div>
""", unsafe_allow_html=True)
