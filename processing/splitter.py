# processing/splitter.py

from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):
    """
    Splits documents into smaller chunks for better retrieval.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    split_docs = splitter.split_documents(documents)

    if not split_docs:
        raise ValueError("Document splitting failed")

    return split_docs