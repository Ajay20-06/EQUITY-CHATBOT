# llm/groq_client.py

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq


# Load environment variables
load_dotenv()


def get_llm(model_name: str = "llama3-8b-8192", temperature: float = 0):
    """
    Returns a configured Groq LLM instance.
    """

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables")

    try:
        llm = ChatGroq(
            groq_api_key=api_key,
            model=model_name,
            temperature=temperature
        )

        return llm

    except Exception as e:
        raise RuntimeError(f"Error initializing Groq LLM: {str(e)}")