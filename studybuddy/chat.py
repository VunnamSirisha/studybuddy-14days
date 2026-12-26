
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

SYSTEM_MESSAGE = SystemMessage(
    content="""You are StudyBuddy, a friendly study helper for beginners.

    Your rules:
    1. Explain topics in simple English.
    2. Encourage the learner.
    3. Give simple examples.
    4. Ask a check-your-understanding question
       at the end of explanations.
    5. Be patient and supportive.
    """
)

MAX_HISTORY_MESSAGES = 4


def chat(history, user_text):
    llm = get_llm()

    if not history:
        history = [SYSTEM_MESSAGE]

    updated_history = history.copy()

    updated_history.append(
        HumanMessage(content=user_text)
    )

    reply = llm.invoke(updated_history)

    updated_history.append(reply)

    system_message = updated_history[0]

    recent_messages = updated_history[1:][-MAX_HISTORY_MESSAGES:]

    updated_history = [system_message] + recent_messages

    return reply.content, updated_history
