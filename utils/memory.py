# utils/memory.py

def init_chat_history(session_state):
    """
    Initialize chat history in Streamlit session.
    """
    if "chat_history" not in session_state:
        session_state.chat_history = []


def update_chat_history(session_state, user_input, response, max_history=5):
    """
    Add new interaction and maintain max history limit.
    """
    session_state.chat_history.append((user_input, response))

    if len(session_state.chat_history) > max_history:
        session_state.chat_history.pop(0)


def get_recent_history(session_state) -> str:
    """
    Format chat history into string.
    """
    history_text = ""

    for user, ai in session_state.chat_history:
        history_text += f"User: {user}\nAI: {ai}\n"

    return history_text.strip()