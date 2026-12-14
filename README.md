# 🤖 Nova AI – Conversational AI Chatbot

A conversational AI chatbot powered by **Groq API and Llama LLM**, built using Python and Streamlit.

Nova AI provides a ChatGPT-style interface with conversational memory, customizable system prompts, streaming AI responses, and secure API key management.

<p align="center">

  **💬 Conversational AI • 🧠 Chat Memory • ⚡ Fast Inference • 🔐 Secure API Integration**

</p>

<p align="center">

  <a href="https://nova-ai-chatbot-he44a355zge2apdjbzwvrm.streamlit.app/">🚀 Live Demo</a> •
  <a href="https://github.com/LakshayTandon02/nova-ai-chatbot">💻 GitHub Repository</a>

</p>

---

## 🌐 Live Demo

Try Nova AI directly in your browser:

**[Launch Nova AI Chatbot](https://nova-ai-chatbot-he44a355zge2apdjbzwvrm.streamlit.app/)**

## ✨ Features

- 🤖 **Groq API Integration:** AI-generated responses using Llama models.
- 💬 **Conversational Interface:** ChatGPT-style interactive experience.
- 🧠 **Chat Memory:** Maintains conversation context during the session.
- 🎯 **System Prompts:** Customize the AI assistant's behavior.
- ⚡ **Fast Inference:** Uses Groq-powered LLM inference.
- 🔄 **Streaming Responses:** Displays generated responses progressively.
- 🎨 **Custom UI:** Interactive interface built with Streamlit.
- 🗑️ **Clear Chat:** Reset the current conversation.
- 🔐 **Secure API Management:** Environment variables and Streamlit Secrets.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Frontend | Streamlit |
| LLM Provider | Groq API |
| Language Model | Llama |
| API Integration | Groq Python SDK |
| Environment Management | Python-dotenv |
| Deployment | Streamlit Community Cloud |
| Version Control | Git & GitHub |

## 🏗️ Architecture

```text
           USER
             |
             v
       STREAMLIT UI
             |
             v
       SESSION STATE
        (Chat History)
             |
             v
        SYSTEM PROMPT
             |
             v
       GROQ API CLIENT
             |
             v
        LLAMA LLM
             |
             v
       AI RESPONSE
             |
             v
       STREAMLIT UI
```

## 🔄 Application Workflow

1. User enters a message in the Streamlit chat interface.
2. The application receives the input.
3. Conversation history is maintained using Streamlit Session State.
4. The system prompt and chat history are prepared.
5. The request is sent to the Groq API.
6. The Llama model generates a response.
7. The response is displayed in the chat interface.
8. Conversation context is maintained for subsequent messages.

## 🧠 Conversation Memory

Nova AI uses Streamlit Session State to maintain conversation history during the current application session.

This allows the chatbot to use previous messages as context when generating new responses.

**Note:** The current implementation uses session-based memory, not persistent database storage.

## ⚡ Groq API Integration

Nova AI uses Groq API to access Llama language models.

Groq provides high-speed inference for supported open-source language models.

The API integration allows the application to:

- Generate conversational responses.
- Process previous conversation context.
- Follow system-level instructions.
- Stream responses progressively.

## 🔐 Environment Configuration

API keys are stored securely and are never hardcoded into the source code.

### Local Development

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

### Streamlit Cloud Deployment

For cloud deployment, configure the API key through Streamlit Community Cloud Secrets.

Open your application settings and add:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

**Important:** Never upload your `.env` file or expose your API key publicly.

## 📁 Project Structure

```text
nova-ai-chatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .devcontainer/
```

## ⚙️ Installation and Setup

### 1. Clone Repository

```bash
git clone https://github.com/LakshayTandon02/nova-ai-chatbot.git
```

### 2. Navigate to Project

```bash
cd nova-ai-chatbot
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Key

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

### 6. Run Application

```bash
streamlit run app.py
```

Open the local URL provided in the terminal.

## 📦 Core Dependencies

- streamlit
- groq
- python-dotenv

Install all dependencies using:

```bash
pip install -r requirements.txt
```

## 🚀 Deployment

Nova AI is deployed using **Streamlit Community Cloud**.

- **Live Application:** https://nova-ai-chatbot-he44a355zge2apdjbzwvrm.streamlit.app/
- **GitHub Repository:** https://github.com/LakshayTandon02/nova-ai-chatbot

## 🎯 Key Concepts Demonstrated

- Python application development
- Large Language Model integration
- Groq API integration
- Prompt engineering
- System prompts and message roles
- Session-based conversation memory
- Streaming responses
- Environment variable management
- Cloud deployment

## 🔮 Future Enhancements

- Retrieval-Augmented Generation (RAG)
- PDF document question answering
- Embeddings and vector databases
- Persistent conversation storage
- User authentication
- Chat export functionality
- Tool calling and AI agents
- LangChain and LangGraph integration
- Voice input and speech responses

## 👨‍💻 Author

**Lakshay Tandon**

Computer Science Engineer | AI/ML & Generative AI Enthusiast

Interested in:
- Artificial Intelligence
- Machine Learning
- Generative AI
- Large Language Models
- Retrieval-Augmented Generation
- AI Agents

GitHub: [LakshayTandon02](https://github.com/LakshayTandon02)

---

⭐ If you find Nova AI interesting, consider starring the repository.

**Built with Python, Streamlit, Groq API and Llama.**
