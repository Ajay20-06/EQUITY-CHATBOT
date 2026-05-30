# retrieval/retriever.py

def get_custom_retriever(vectordb, k=4):
    """
    Creates a retriever with custom search parameters.
    """

    retriever = vectordb.as_retriever(
        search_type="similarity",   # basic similarity search
        search_kwargs={"k": k}
    )

    return retriever


def retrieve_documents(retriever, query: str):
    """
    Retrieves relevant documents based on user query.
    """

    if not query:
        raise ValueError("Query cannot be empty")

    try:
        docs = retriever.get_relevant_documents(query)

        if not docs:
            return []

        return docs

    except Exception as e:
        raise RuntimeError(f"Error during retrieval: {str(e)}")