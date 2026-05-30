import re
from langchain_core.documents import Document


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\x00-\x7F]+", " ", text)
    return text.strip()


def clean_documents(documents: list[Document]) -> list[Document]:
    cleaned_docs = []

    for doc in documents:
        cleaned_content = clean_text(doc.page_content)

        if not cleaned_content:
            continue

        cleaned_doc = Document(
            page_content=cleaned_content,
            metadata=doc.metadata
        )

        cleaned_docs.append(cleaned_doc)

    return cleaned_docs