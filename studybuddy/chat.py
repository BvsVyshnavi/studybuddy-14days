from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()


def chat(history, user_text):

    if not history:
        history = [
            SystemMessage(
                content="You are StudyBuddy, a friendly study helper for beginners. "
                "Encourage learners and ask a check-your-understanding question "
                "at the end of explanations."
            )
        ]

    history.append(HumanMessage(content=user_text))

    reply = llm.invoke(history)

    history.append(reply)

    # Keep system message and last 4 messages
   # No trimming - keep complete conversation history

    return reply.content, history