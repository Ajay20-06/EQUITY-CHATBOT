from langchain_community.document_loaders import WebBaseLoader


def load_urls(urls: list[str]):
    if not urls:
        raise ValueError("No URLs provided")

    try:
        loader = WebBaseLoader(urls)
        documents = loader.load()

        if not documents:
            raise ValueError("No content could be loaded from URLs")

        return documents

    except Exception as e:
        raise RuntimeError(f"Error loading URLs: {str(e)}")