# 🤖 Nova AI — Conversational AI Chatbot

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-Framework-red?style=for-the-badge&logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Mistral-LLM-orange?style=for-the-badge" alt="Mistral">
  <img src="https://img.shields.io/badge/Generative%20AI-Project-purple?style=for-the-badge" alt="Generative AI">
</p>

<p align="center">
  <strong>A professional conversational AI assistant powered by Mistral LLM and built with Python & Streamlit.</strong>
</p>

<p align="center">
  💬 Chat Memory &nbsp; • &nbsp;
  🧠 System Prompt &nbsp; • &nbsp;
  ⚡ Streaming Responses &nbsp; • &nbsp;
  🎨 Custom UI &nbsp; • &nbsp;
  🔐 Secure API Integration
</p>

<p align="center">
  <a href="https://nova-ai-chatbot-he44a355zge2apdjbzwvrm.streamlit.app/">
    🚀 <strong>Live Demo</strong>
  </a>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="https://github.com/LakshayTandon02/nova-ai-chatbot">
    💻 <strong>GitHub Repository</strong>
  </a>
</p>

---

## 🌐 Live Demo

🚀 **Try Nova AI:**  
https://nova-ai-chatbot-he44a355zge2apdjbzwvrm.streamlit.app/

💻 **Source Code:**  
https://github.com/LakshayTandon02/nova-ai-chatbot

Nova AI is deployed using **Streamlit Community Cloud** and can be accessed directly from the browser.

---

## 📌 Overview

**Nova AI** is a conversational Generative AI chatbot built using **Python, Streamlit, and Mistral LLM**.

The application provides a ChatGPT-style conversational experience where users can ask questions, continue conversations, and receive AI-generated responses while maintaining conversation context during the current session.

The project was built to understand the fundamentals of modern **LLM application development**, including API integration, prompt engineering, system prompts, message roles, conversation memory, streaming responses, secure API configuration, error handling, and cloud deployment.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🤖 Mistral LLM | AI-powered responses using Mistral Large |
| 💬 Conversational Chat | ChatGPT-style conversational interface |
| 🧠 Chat Memory | Maintains conversation context during the session |
| 🎯 System Prompt | Controls AI behavior and response style |
| ⚡ Streaming Responses | Progressive response generation |
| 🎨 Custom UI | Professional Streamlit interface |
| 🗑️ Clear Conversation | Reset the current conversation |
| 🔐 Secure API Key | Environment variables and Streamlit Secrets |
| 🛡️ Error Handling | Handles API and runtime errors |
| 🌐 Live Deployment | Deployed using Streamlit Community Cloud |

---

## 🏗️ Architecture

<pre>
                         ┌───────────────────┐
                         │       USER        │
                         │  Enters Message   │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │   STREAMLIT UI    │
                         │   Chat Interface  │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │   SESSION STATE   │
                         │   Chat History    │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │  SYSTEM PROMPT   │
                         │        +          │
                         │ Conversation Data │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │    MISTRAL API    │
                         │   Mistral Large   │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │   AI RESPONSE     │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │ DISPLAY RESPONSE  │
                         │  + Save History   │
                         └───────────────────┘
</pre>

---

## 🔄 Application Workflow

When a user sends a message, Nova AI follows this pipeline:

<pre>
User enters message
        ↓
Streamlit receives input
        ↓
Message added to session history
        ↓
System prompt is added
        ↓
Conversation context is prepared
        ↓
Request sent to Mistral API
        ↓
Mistral LLM generates response
        ↓
Response displayed to user
        ↓
AI response saved to session history
</pre>

---

## 🧠 Conversation Memory

Nova AI uses **Streamlit Session State** to maintain conversation history during the current session.

Each message is stored as a structured message object.

### User Message

<pre>
{
    "role": "user",
    "content": "What is RAG?"
}
</pre>

### Assistant Message

<pre>
{
    "role": "assistant",
    "content": "RAG stands for Retrieval-Augmented Generation..."
}
</pre>

The conversation history is combined with the system prompt and sent to the LLM with every new request.

### Memory Flow

<pre>
User Message
     ↓
Session State
     ↓
Previous Conversation
     ↓
System Prompt + History
     ↓
Mistral LLM
     ↓
AI Response
     ↓
Session State
</pre>

> **Note:** The current implementation provides session-based conversational memory. It does not use persistent database storage.

---

## 🎯 System Prompt

Nova AI uses a system-level prompt to control how the assistant behaves.

<pre>
You are Nova AI, a helpful, intelligent and professional
AI assistant.

Give clear, accurate and concise answers.
Explain technical concepts in a beginner-friendly way.
Use examples when useful.
</pre>

### Message Roles

<pre>
system
   ↓
Defines AI behavior and instructions

user
   ↓
Contains the user's message

assistant
   ↓
Contains the AI's previous response
</pre>

---

## ⚡ Streaming Responses

Nova AI supports progressive response generation to provide a smoother user experience.

Instead of waiting for the complete response to appear at once, responses can be displayed progressively.

<pre>
User
 ↓
Mistral LLM
 ↓
Generated Tokens
 ↓
Progressive Display
 ↓
Complete Response
</pre>

This creates a more natural conversational experience similar to modern AI chat applications.

---

## 🔐 Secure API Configuration

The Mistral API key is **never hardcoded** into the source code.

### Local Development

Create a `.env` file:

<pre>
MISTRAL_API_KEY=your_mistral_api_key
</pre>

The `.env` file is excluded from Git using `.gitignore`.

### Deployment

For the deployed application, the API key is stored securely using **Streamlit Secrets**.

<pre>
GitHub Repository
      │
      ├── app.py
      ├── requirements.txt
      ├── README.md
      └── .gitignore
           
      ❌ .env is NOT uploaded

Streamlit Cloud
      │
      └── MISTRAL_API_KEY
          stored as Secret
</pre>

> ⚠️ Never expose your API key publicly or commit it to GitHub.

---

## 🛠️ Tech Stack

### Programming Language

- 🐍 Python

### Generative AI

- 🤖 Mistral LLM
- Mistral Python SDK
- Prompt Engineering

### Frontend / UI

- 🎨 Streamlit
- HTML
- CSS

### Configuration

- 🔐 Python-dotenv
- Environment Variables
- Streamlit Secrets

### Development & Deployment

- Git
- GitHub
- Python Virtual Environment
- Streamlit Community Cloud

---

## 📁 Project Structure

<pre>
nova-ai-chatbot/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
</pre>

### `.gitignore`

<pre>
.env
.venv/
__pycache__/
</pre>

The `.env` file is intentionally excluded to protect the Mistral API key.

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

<pre>
git clone https://github.com/LakshayTandon02/nova-ai-chatbot.git
</pre>

Navigate into the project:

<pre>
cd nova-ai-chatbot
</pre>

### 2. Create a Virtual Environment

#### Windows

<pre>
python -m venv .venv
.venv\Scripts\activate
</pre>

#### macOS / Linux

<pre>
python3 -m venv .venv
source .venv/bin/activate
</pre>

### 3. Install Dependencies

<pre>
pip install -r requirements.txt
</pre>

### 4. Configure API Key

Create a `.env` file in the project root:

<pre>
MISTRAL_API_KEY=your_mistral_api_key
</pre>

Do not upload this file to GitHub.

### 5. Run the Application

<pre>
streamlit run app.py
</pre>

The application will open in your browser.

---

## 📦 Requirements

Core dependencies used in the project:

<pre>
streamlit
mistralai
python-dotenv
</pre>

Install all dependencies using:

<pre>
pip install -r requirements.txt
</pre>

---

## 💡 Example Conversation

### User

<pre>
Explain what an LLM is.
</pre>

### Nova AI

<pre>
An LLM (Large Language Model) is a machine learning
model trained on large amounts of text data to understand
and generate human-like language.
</pre>

---

## 🧠 Conversation Context Example

<pre>
User:
My name is Lakshay.

Nova AI:
Nice to meet you, Lakshay!

User:
What is my name?

Nova AI:
Your name is Lakshay.
</pre>

This demonstrates the application's session-based conversational context.

---

## 🧩 Core Concepts Learned

This project helped build a practical understanding of:

<pre>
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
   ↓
Cloud Deployment
</pre>

---

## 🚀 Future Improvements

Planned improvements include:

- [ ] 📄 PDF document support
- [ ] 🔎 Retrieval-Augmented Generation (RAG)
- [ ] 🧮 Embeddings
- [ ] 🗃️ Vector Database
- [ ] 📚 Document-based Question Answering
- [ ] 💾 Persistent Chat History
- [ ] 👤 User Authentication
- [ ] 📊 Token and Usage Tracking
- [ ] 📥 Chat Export
- [ ] 🛠️ Tool Calling
- [ ] 🤖 AI Agents
- [ ] 🔗 LangGraph Integration
- [ ] 🔌 MCP Integration

---

## 🎓 Generative AI Learning Roadmap

Nova AI is the first step in a broader Generative AI learning journey.

<pre>
LLM API
   ↓
Conversational Chatbot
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
</pre>

---

## 📊 Project Highlights

<pre>
🤖 LLM-Powered Application
        +
💬 Conversational Interface
        +
🧠 Session-Based Memory
        +
🎯 Prompt Engineering
        +
⚡ Streaming Responses
        +
🔐 Secure API Management
        +
☁️ Cloud Deployment
</pre>

---

## 🌐 Deployment

Nova AI is deployed using **Streamlit Community Cloud**.

### 🚀 Live Application

**[Open Nova AI](https://nova-ai-chatbot-he44a355zge2apdjbzwvrm.streamlit.app/)**

### 💻 Source Code

**[GitHub Repository](https://github.com/LakshayTandon02/nova-ai-chatbot)**

---

## 👨‍💻 Author

### Lakshay Tandon

**Computer Science Engineer | AI/ML & Generative AI Enthusiast**

Interested in:

- 🤖 Artificial Intelligence
- 🧠 Machine Learning
- ✨ Generative AI
- 🔗 Large Language Models
- 📚 RAG Systems
- 🛠️ AI Agents
- 📊 Data Science

---

## ⭐ Support

If you found this project useful or interesting, consider giving the repository a ⭐.

<p align="center">
  <strong>Built with 🐍 Python • 🎨 Streamlit • 🤖 Mistral AI</strong>
</p>
