# utils/prompts.py

def build_equity_prompt(context: str, question: str, history: str = "") -> str:
    """
    Builds a structured prompt for equity research analysis.
    """

    history_block = ""
    if history:
        history_block = "Previous Conversation:\n" + history

    prompt = f"""
You are an AI-powered Equity Research Analyst.

Instructions:
- Use ONLY the provided context
- Do NOT hallucinate
- If unsure, say "I don't know"
- Focus on financial insights

{history_block}

Context:
{context}

Question:
{question}

Provide structured output:

Summary:
Key Insights:
Risks:
Growth Opportunities:
"""

    return prompt.strip()