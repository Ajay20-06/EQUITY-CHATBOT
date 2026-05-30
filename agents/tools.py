# agents/tools.py

from langchain.tools import Tool


def create_rag_tool(generate_answer_fn, llm, retriever):
    """
    Wrap your RAG pipeline as a tool.
    """

    def rag_tool_func(query: str):
        return generate_answer_fn(llm, retriever, query)

    rag_tool = Tool(
        name="RAG_QA",
        func=rag_tool_func,
        description=(
            "Use this tool to answer questions based on provided documents or links. "
            "Best for financial analysis, summaries, and insights."
        ),
    )

    return rag_tool