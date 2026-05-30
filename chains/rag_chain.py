# chains/rag_chain.py

from typing import List
from langchain_core.documents import Document


def format_documents(docs: List[Document]) -> str:
    """
    Convert retrieved documents into a single context string.
    """

    context = ""

    for i, doc in enumerate(docs):
        context += f"\nSource {i+1}:\n{doc.page_content}\n"

    return context.strip()


def build_prompt(context: str, question: str) -> str:
    """
    Build the final prompt for the LLM.
    """

    prompt = f"""
You are an AI-powered equity research analyst.

Use ONLY the provided context to answer the question.
If the answer is not in the context, say "I don't know".

Provide:
- Clear summary
- Key financial insights
- Risks (if applicable)

Context:
{context}

Question:
{question}

Answer:
"""

    return prompt.strip()


def generate_answer(llm, retriever, question: str):
    """
    Main RAG pipeline: retrieve → prompt → LLM → answer
    """

    if not question:
        raise ValueError("Question cannot be empty")

    try:
        # Step 1: Retrieve relevant documents
        docs = retriever.get_relevant_documents(question)

        if not docs:
            return "No relevant information found."

        # Step 2: Format context
        context = format_documents(docs)

        # Step 3: Build prompt
        prompt = build_prompt(context, question)

        # Step 4: Call LLM
        response = llm.invoke(prompt)

        return response.content

    except Exception as e:
        raise RuntimeError(f"Error generating answer: {str(e)}")