# vectorstore/db.py

from langchain_community.vectorstores import Chroma
import os


PERSIST_DIRECTORY = "data/chroma"


def create_vectorstore(documents, embedding_model):
    """
    Creates and persists a Chroma vector database from documents.
    """

    if not documents:
        raise ValueError("No documents provided for vector store")

    vectordb = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        persist_directory=PERSIST_DIRECTORY
    )

    vectordb.persist()

    return vectordb


def load_vectorstore(embedding_model):
    """
    Loads existing Chroma vector database.
    """

    if not os.path.exists(PERSIST_DIRECTORY):
        raise FileNotFoundError("Vector store not found. Please process documents first.")

    vectordb = Chroma(
        persist_directory=PERSIST_DIRECTORY,
        embedding_function=embedding_model
    )

    return vectordb


def get_retriever(vectordb, k=4):
    """
    Returns a retriever for similarity search.
    """

    retriever = vectordb.as_retriever(search_kwargs={"k": k})

    return retriever