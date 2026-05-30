

import os
import shutil

CHROMA_PATH = "data/chroma"


def ensure_data_dirs():
    """
    Create required data directories if they don't exist.
    """
    os.makedirs(CHROMA_PATH, exist_ok=True)


def reset_vectorstore():
    """
    Deletes existing vector database (use when embeddings change).
    """
    if os.path.exists(CHROMA_PATH):
        shutil.rmtree(CHROMA_PATH)
        print("Vector store reset complete.")
    else:
        print("No vector store found.")