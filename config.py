# config.py

import os

# ==============================
# LLM CONFIG (Groq)
# ==============================

MODEL_NAME = "llama3-8b-8192"
TEMPERATURE = 0


# ==============================
# EMBEDDINGS CONFIG
# ==============================

EMBEDDING_MODEL = "openai"   # or "huggingface" later


# ==============================
# TEXT SPLITTING
# ==============================

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


# ==============================
# RETRIEVAL
# ==============================

TOP_K = 4


# ==============================
# VECTOR DB
# ==============================

PERSIST_DIRECTORY = "data/chroma"


# ==============================
# MEMORY
# ==============================

MAX_CHAT_HISTORY = 5


# ==============================
# APP SETTINGS
# ==============================

APP_TITLE = "📊 Equity Research AI Assistant"