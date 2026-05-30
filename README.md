# 🚀 AI Equity Research Assistant

### 📊 AI-Powered Equity Research Assistant using Retrieval-Augmented Generation (RAG)

Transform any financial article, company report, news link, research webpage, or knowledge source into an interactive AI-powered research assistant.

---

# 🌟 Overview

AI Equity Research Assistant is a Retrieval-Augmented Generation (RAG) application that enables users to create a custom knowledge base from web content and interact with it through natural language conversations.

Instead of relying solely on an LLM's pre-trained knowledge, the system retrieves relevant information from user-provided sources and generates context-aware answers grounded in actual content.

Users can:

- 🌐 Provide one or more URLs
- 📄 Automatically extract and process content
- 🧠 Build a searchable vector knowledge base
- 🔍 Perform semantic search
- 💬 Ask questions in natural language
- 📊 Receive structured research-oriented insights

This project demonstrates practical LLM engineering concepts including document ingestion, vector databases, embeddings, retrieval systems, prompt engineering, and RAG pipelines.

---

# 🎯 Key Features

## 🌐 Multi-URL Content Ingestion

- Load and process multiple webpages simultaneously
- Automatic content extraction
- Source-aware document handling

## 🧹 Intelligent Document Processing

- Text cleaning
- Content normalization
- Noise reduction
- Smart chunking strategy

## 🔍 Semantic Search

- Context-aware retrieval
- Similarity-based search
- Vector embeddings powered retrieval

## 🗄️ Persistent Vector Database

- ChromaDB integration
- Local persistence
- Fast similarity search

## ⚡ High-Speed AI Responses

- Groq-powered LLM inference
- Low latency responses
- Efficient context utilization

## 📊 Equity Research Focus

- Executive summaries
- Risk analysis
- Growth opportunity identification
- Key insight extraction

## 💬 Interactive Chat Experience

- Modern Streamlit interface
- Conversation history
- Real-time interaction

---

# 🏗️ System Architecture

```text
                    User URLs
                        │
                        ▼
              ┌──────────────────┐
              │ Web Loader       │
              └──────────────────┘
                        │
                        ▼
              ┌──────────────────┐
              │ Text Cleaning    │
              └──────────────────┘
                        │
                        ▼
              ┌──────────────────┐
              │ Text Chunking    │
              └──────────────────┘
                        │
                        ▼
              ┌──────────────────┐
              │ Embeddings       │
              │ HuggingFace      │
              └──────────────────┘
                        │
                        ▼
              ┌──────────────────┐
              │ ChromaDB         │
              │ Vector Store     │
              └──────────────────┘
                        │
                        ▼
                 User Query
                        │
                        ▼
              ┌──────────────────┐
              │ Retriever        │
              └──────────────────┘
                        │
                        ▼
                Relevant Context
                        │
                        ▼
              ┌──────────────────┐
              │ Groq LLM         │
              └──────────────────┘
                        │
                        ▼
                  Final Answer
```

---

# 🛠️ Tech Stack

## Frontend

- Streamlit

## Backend

- Python
- LangChain

## LLM

- Groq
- Llama 3

## Embeddings

- Sentence Transformers
- all-MiniLM-L6-v2

## Vector Database

- ChromaDB

## Document Processing

- LangChain Document Loaders
- Recursive Character Text Splitter

## Environment Management

- Python Virtual Environment
- dotenv

---

# 📂 Project Structure

```text
equitychatbot/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
├── README.md
│
├── ingestion/
│   ├── __init__.py
│   ├── loader.py
│   └── cleaner.py
│
├── processing/
│   ├── __init__.py
│   ├── splitter.py
│   └── embeddings.py
│
├── vectorstore/
│   ├── __init__.py
│   └── db.py
│
├── retrieval/
│   ├── __init__.py
│   └── retriever.py
│
├── llm/
│   ├── __init__.py
│   └── groq_client.py
│
├── chains/
│   ├── __init__.py
│   └── rag_chain.py
│
├── utils/
│   ├── __init__.py
│   ├── prompts.py
│   └── memory.py
│
├── data/
│   └── chroma/
│
└── agents/
    ├── __init__.py
    ├── agent.py
    └── tools.py
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/Ajay20-06/EQUITY-CHATBOT.git
cd EQUITY-CHATBOT
```

## 2. Create Virtual Environment

```bash
python -m venv venv
```

## 3. Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

---

# ▶️ Running the Application

```bash
streamlit run app.py
```

---

# 💡 Example Workflow

## Step 1

Paste URLs:

```text
https://en.wikipedia.org/wiki/Tesla,_Inc.
https://www.tesla.com/blog
```

## Step 2

Click:

```text
Process Links
```

## Step 3

Ask Questions:

```text
What are Tesla's primary revenue streams?
```

```text
What growth opportunities does Tesla have?
```

```text
What risks are mentioned in the provided sources?
```

---

# 🚀 Future Enhancements

### AI Features

- PDF Upload Support
- Annual Report Analysis
- SEC Filing Analysis
- Earnings Call Analysis
- Research Report Generation
- Multi-Document Summarization

### Agentic AI Features

- Tool Calling
- Financial API Integration
- Web Search Integration
- Autonomous Research Workflows

### Product Features

- Authentication
- User Workspaces
- Saved Research Sessions
- Export to PDF
- Dashboard Analytics

---

# 🎓 Skills Demonstrated

## Artificial Intelligence

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Vector Embeddings
- Prompt Engineering
- LLM Integration

## Software Engineering

- Modular Architecture
- Clean Code Principles
- Environment Configuration
- Error Handling

## Backend Development

- API Integration
- Data Processing Pipelines
- Vector Databases
- Information Retrieval Systems

## LLM Engineering

- LangChain
- Groq Integration
- Context Retrieval
- Knowledge Grounding

## Frontend Development

- Streamlit
- Interactive User Interfaces
- Session State Management

---

# 📈 Why This Project Matters

Most AI chatbots answer questions using only their training data.

This project enables an LLM to:

✅ Read external knowledge sources

✅ Build a custom knowledge base

✅ Retrieve relevant information

✅ Generate grounded responses

✅ Support research-oriented workflows

This architecture closely mirrors the design patterns used in modern enterprise AI systems and production-grade RAG applications.

---

# 🏆 Project Highlights

- Built an end-to-end RAG pipeline using LangChain
- Integrated Groq LLMs for ultra-fast inference
- Implemented semantic search using vector embeddings
- Designed a modular, scalable architecture
- Developed an interactive Streamlit interface
- Created a foundation for future Agentic AI workflows

---

# 👨‍💻 Author

**Ajay Tadkamadla**

B.Tech Computer Science Engineering

Interests:

- Generative AI
- LLM Engineering
- Retrieval-Augmented Generation
- Backend Development
- Software Engineering
- Agentic AI Systems

---

# ⭐ Support

If you found this project useful:

- Star the repository
- Share feedback
- Contribute improvements

---

## 🚀 Building the Future of AI-Powered Research, One Query at a Time.