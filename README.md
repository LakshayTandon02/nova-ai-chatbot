# 🤖 Nova AI — Conversational AI Chatbot

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-Framework-red?style=for-the-badge&logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Mistral-LLM-orange?style=for-the-badge" alt="Mistral">
  <img src="https://img.shields.io/badge/GenAI-Project-purple?style=for-the-badge" alt="Generative AI">
</p>

<p align="center">
  <b>A professional conversational AI assistant powered by Mistral LLM and built with Python + Streamlit.</b>
</p>

<p align="center">
  💬 Chat Memory &nbsp;•&nbsp;
  🧠 System Prompt &nbsp;•&nbsp;
  ⚡ Streaming &nbsp;•&nbsp;
  🎨 Custom UI &nbsp;•&nbsp;
  🔐 Secure API Configuration
</p>

---

## 📸 Project Preview

> Add your application screenshots inside an `assets` folder and update the paths below.

### 🖥️ Main Chat Interface

<p align="center">
  <img src="assets/nova-ai-home.png" alt="Nova AI Chat Interface" width="850">
</p>

### 💬 Conversational Memory

<p align="center">
  <img src="assets/chat-memory.png" alt="Nova AI Chat Memory" width="850">
</p>

### ⚙️ Settings & Sidebar

<p align="center">
  <img src="assets/sidebar.png" alt="Nova AI Sidebar" width="850">
</p>

---

# 🚀 Overview

**Nova AI** is a conversational Generative AI application that allows users to interact with a Large Language Model through a clean, responsive web interface.

The application uses the **Mistral Large LLM** through the Mistral API and provides conversational memory, system-level instructions, streaming responses, error handling, and a custom Streamlit interface.

The project was built to understand the fundamentals of **LLM application development** rather than simply using a pre-built chatbot framework.

---

# ✨ Features

| Feature              | Description                                                  |
| -------------------- | ------------------------------------------------------------ |
| 🤖 Mistral LLM       | Uses Mistral Large for AI-powered responses                  |
| 💬 Chat Interface    | Clean ChatGPT-style conversational interface                 |
| 🧠 Chat Memory       | Maintains conversation context using Streamlit Session State |
| 🎯 System Prompt     | Controls assistant behavior and response style               |
| ⚡ Streaming          | Displays responses progressively for a better UX             |
| 🎨 Custom UI         | Custom CSS and responsive Streamlit layout                   |
| 🗑️ Clear Chat       | Reset conversation with one click                            |
| 🔐 Secure API Key    | API credentials stored using environment variables           |
| 🛡️ Error Handling   | Handles API and runtime errors gracefully                    |
| 📱 Responsive Layout | Wide layout designed for comfortable conversations           |

---

# 🏗️ Architecture

```text
                    ┌──────────────────────┐
                    │      User            │
                    │  Enters a Message    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Streamlit UI      │
                    │   Chat Interface     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Session State     │
                    │    Chat History      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    System Prompt     │
                    │ + Conversation       │
                    │      Context         │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │     Mistral API      │
                    │  Mistral Large LLM   │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Generated Answer   │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │  Display Response    │
                    │ + Save to History    │
                    └──────────────────────┘
```

---

# 🧠 How Chat Memory Works

Nova AI maintains conversation context using Streamlit's `session_state`.

Each message is stored as a structured object:

```python
{
    "role": "user",
    "content": "What is RAG?"
}
```

Assistant responses are stored similarly:

```python
{
    "role": "assistant",
    "content": "RAG stands for Retrieval-Augmented Generation..."
}
```

The complete conversation is then sent to the LLM for every new request.

```text
User Message
      │
      ▼
Add to History
      │
      ▼
Previous Messages
      │
      ▼
System Prompt + History
      │
      ▼
Mistral LLM
      │
      ▼
AI Response
      │
      ▼
Save Response
```

> **Note:** This is session-based conversational memory. It is not persistent long-term memory or database-backed memory.

---

# 🎯 System Prompt

Nova AI uses a system-level instruction to guide the behavior of the assistant.

```text
You are Nova AI, a helpful, intelligent and professional
AI assistant.

Give clear, accurate and concise answers.
Explain technical concepts in a beginner-friendly way.
Use examples when useful.
```

The message roles follow the standard conversational structure:

```text
system      → Defines AI behavior
user        → User's message
assistant   → Model's previous response
```

---

# 🔄 Request Flow

When a user sends a message, the application follows this pipeline:

```text
1. User enters message
          ↓
2. Streamlit receives input
          ↓
3. Message is added to session history
          ↓
4. System prompt is added
          ↓
5. Conversation context is sent to Mistral
          ↓
6. Mistral generates response
          ↓
7. Response is displayed
          ↓
8. Response is stored in chat history
```

---

# 🛠️ Tech Stack

### Programming Language

* 🐍 Python

### Frontend / UI

* 🎨 Streamlit
* HTML
* CSS

### Generative AI

* 🤖 Mistral LLM
* Mistral Python SDK

### Configuration

* 🔐 Python-dotenv
* Environment Variables

### Development

* Git
* GitHub
* Python Virtual Environment

---

# 📁 Project Structure

```text
nova-ai-chatbot/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── assets/
    ├── nova-ai-home.png
    ├── chat-memory.png
    └── sidebar.png
```

> `.env` is intentionally excluded from the repository using `.gitignore`.

---

# ⚙️ Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/LakshayTandon02/nova-ai-chatbot.git
cd nova-ai-chatbot
```

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Mistral API Key

Create a `.env` file in the project root:

```env
MISTRAL_API_KEY=your_mistral_api_key
```

⚠️ **Never commit your API key to GitHub.**

The `.gitignore` file already excludes `.env`.

---

## 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

# 🔐 Environment Variables

| Variable          | Description                               |
| ----------------- | ----------------------------------------- |
| `MISTRAL_API_KEY` | API key used to authenticate with Mistral |

Example:

```env
MISTRAL_API_KEY=xxxxxxxxxxxxxxxx
```

---

# 💡 Example Conversations

### Example 1 — General Question

```text
User:
Explain Large Language Models.

Nova AI:
An LLM is a machine learning model trained on
large amounts of text...
```

### Example 2 — Conversational Context

```text
User:
My name is Lakshay.

Nova AI:
Nice to meet you, Lakshay!

User:
What is my name?

Nova AI:
Your name is Lakshay.
```

This demonstrates the application's session-based conversation memory.

---

# 📊 Core Concepts Learned

This project was built to understand the fundamentals behind modern LLM applications:

```text
Python
  ↓
API Integration
  ↓
LLM
  ↓
Prompt Engineering
  ↓
System Prompts
  ↓
Message Roles
  ↓
Conversation Memory
  ↓
Session State
  ↓
Streaming
  ↓
GenAI Application
```

---

# 🚀 Future Improvements

Planned improvements include:

* [ ] 🌡️ Adjustable temperature
* [ ] 📊 Token and usage tracking
* [ ] 📥 Export conversations
* [ ] 💾 Persistent chat history
* [ ] 🔐 Authentication
* [ ] 📄 PDF document support
* [ ] 🔎 Retrieval-Augmented Generation (RAG)
* [ ] 🧠 Vector database integration
* [ ] 🛠️ Tool calling
* [ ] 🤖 Agentic AI capabilities

---

# 🎓 Learning Journey

This project represents the first step in my Generative AI learning journey.

The planned progression is:

```text
LLM API
   ↓
Chatbot
   ↓
RAG
   ↓
Embeddings
   ↓
Vector Databases
   ↓
Tool Calling
   ↓
AI Agents
   ↓
LangGraph
   ↓
MCP
   ↓
Multi-Agent Systems
```

---

# 👨‍💻 Author

### Lakshay Tandon

Computer Science Engineer | AI / ML & Generative AI Enthusiast

Building projects around:

* 🤖 Artificial Intelligence
* 🧠 Machine Learning
* ✨ Generative AI
* 🔗 LLM Applications
* 📚 RAG Systems
* 🛠️ AI Agents

---

# ⭐ Support

If you found this project useful or interesting, consider giving the repository a ⭐.

<p align="center">

**Built with Python • Streamlit • Mistral AI**

</p>
