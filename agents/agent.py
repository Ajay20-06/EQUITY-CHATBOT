# agents/agent.py

from langchain.agents import AgentExecutor,create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate   # ✅ MISSING IMPORT FIXED

from .tools import create_rag_tool


def get_agent_executor(llm, retriever, rag_chain_func):
    tool = create_rag_tool(retriever, rag_chain_func)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an AI equity research assistant. Use tools when needed."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ])

    agent = create_tool_calling_agent(
        llm=llm,
        tools=[tool],
        prompt=prompt
    )

    agent_executor = AgentExecutor(
        agent=agent,
        tools=[tool],
        verbose=True
    )

    return agent_executor


def run_agent(agent_executor, query, chat_history):
    response = agent_executor.invoke({
        "input": query
    })

    return response["output"]