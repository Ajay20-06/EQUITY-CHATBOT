# app.py

import streamlit as st

# Setup
from data.setup import ensure_data_dirs

# Backend imports
from ingestion import load_urls, clean_documents
from processing import split_documents, get_embedding_model
from vectorstore import create_vectorstore, load_vectorstore, get_retriever
from llm import get_llm
from chains import generate_answer

from utils import (
    init_chat_history,
    update_chat_history
)

from config import APP_TITLE

# ==============================
# INITIAL SETUP
# ==============================

ensure_data_dirs()

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="📊",
    layout="wide"
)

st.title(APP_TITLE)
st.markdown("### 📊 AI Equity Research Assistant")

# ==============================
# SIDEBAR (INPUT LINKS)
# ==============================

with st.sidebar:
    st.header("🔗 Data Sources")

    urls_input = st.text_area(
        "Enter URLs (one per line)",
        height=200,
        placeholder="https://example.com/article1\nhttps://example.com/article2"
    )

    process_button = st.button("⚡ Process Links")

    if st.button("🗑 Clear Chat"):
        st.session_state.chat_history = []

# ==============================
# SESSION STATE INIT
# ==============================

init_chat_history(st.session_state)

if "ready" not in st.session_state:
    st.session_state.ready = False

# ==============================
# PROCESS LINKS
# ==============================

if process_button:
    if not urls_input.strip():
        st.warning("Please enter at least one URL")
    else:
        with st.spinner("Processing links... ⏳"):

            urls = [url.strip() for url in urls_input.split("\n") if url.strip()]

            # 1. Load
            docs = load_urls(urls)

            # 2. Clean
            clean_docs = clean_documents(docs)

            # 3. Split
            chunks = split_documents(clean_docs)

            # 4. Embeddings
            embedding_model = get_embedding_model()

            # 5. Store
            create_vectorstore(chunks, embedding_model)

            # 6. Load DB
            vectordb = load_vectorstore(embedding_model)

            # 7. Retriever
            retriever = get_retriever(vectordb)

            # 8. LLM
            llm = get_llm()

            # Save in session
            st.session_state.retriever = retriever
            st.session_state.llm = llm
            st.session_state.ready = True

        st.success("✅ Links processed successfully!")

# ==============================
# CHAT UI
# ==============================

st.markdown("### 💬 Ask Questions")

if not st.session_state.ready:
    st.info("👈 Add links and click 'Process Links' to start")
else:
    user_query = st.chat_input("Ask about the content...")

    if user_query:
        # Show user message
        st.chat_message("user").write(user_query)

        # Generate response
        with st.spinner("Thinking... 🤖"):

            response = generate_answer(
                st.session_state.retriever,
                st.session_state.llm,
                user_query
            )

        # Show AI response
        st.chat_message("assistant").write(response)

        # Save chat
        update_chat_history(
            st.session_state,
            user_query,
            response
        )

# ==============================
# CHAT HISTORY DISPLAY
# ==============================

if st.session_state.chat_history:
    st.markdown("### 🧠 Conversation History")

    for user, ai in st.session_state.chat_history:
        with st.expander(f"🧑 {user}"):
            st.write(ai)

# ==============================
# FOOTER
# ==============================

st.caption("Built using LangChain + Streamlit + RAG")