
from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from studybuddy.llm import get_llm

# Initialize the language model
llm = get_llm()

# StudyBuddy personality
SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly study helper "
        "for beginners. "
        "Encourage learners and explain concepts simply. "
        "Be patient and supportive. "
        "At the end of explanations, ask a "
        "check-your-understanding question."
    )
)


def chat(history, user_text):

    # Add the system message if history is empty
    if not history:
        history = [SYSTEM_MESSAGE]

    # Add user's message
    history.append(HumanMessage(content=user_text))

    # Send complete conversation to the LLM
    reply = llm.invoke(history)

    # Store AI response in history
    history.append(reply)

    # Keep system message + last 4 messages
    history = [history[0]] + history[-4:]

    return reply.content, history
