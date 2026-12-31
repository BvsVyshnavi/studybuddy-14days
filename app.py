
import streamlit as st

from studybuddy.llm import get_llm
from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_chain
)
from studybuddy.rag import rag_chain
from studybuddy.loaders import load_all

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚"
)

SYSTEM = {
    "role": "system",
    "content": (
        "You are StudyBuddy, a friendly and patient study helper. "
        "Explain topics in simple words."
    )
}

st.title("📚 StudyBuddy")
st.write("Your personal AI study assistant!")

# Sidebar
st.sidebar.title("StudyBuddy Tools")

mode = st.sidebar.radio(
    "Choose a mode:",
    [
        "AI Chat",
        "Explain",
        "Flashcards",
        "Summarise My Notes",
        "Ask My Notes"
    ]
)

topic = st.sidebar.text_input("Enter a study topic")

# Explain
if mode == "Explain":
    if st.button("Explain"):
        if topic:
            with st.spinner("Preparing explanation..."):
                answer = study_chain.invoke({
                    "level": "beginner",
                    "topic": topic
                })

            st.subheader("📖 Explanation")
            st.write(answer)
        else:
            st.warning("Please enter a topic.")

# Flashcards
elif mode == "Flashcards":
    if st.button("Create Flashcards"):
        if topic:
            with st.spinner("Creating flashcards..."):
                result = make_flashcards(topic)

            st.subheader(f"📝 Flashcards: {topic}")

            for i, card in enumerate(result.cards, 1):
                with st.expander(
                    f"Card {i}: {card.question}"
                ):
                    st.write(card.answer)
        else:
            st.warning("Please enter a topic.")

# Summarise My Notes
elif mode == "Summarise My Notes":
    if st.button("Summarise Notes"):
        with st.spinner("Loading and summarising your notes..."):
            documents = load_all("data")

            if documents:
                text = "\n\n".join(
                    doc.page_content for doc in documents
                )

                summary = summarise_chain.invoke({
                    "text": text[:12000]
                })

                st.subheader("📑 Your Notes Summary")
                st.write(summary)
            else:
                st.warning(
                    "No PDF or text documents found in data folder."
                )

# Ask My Notes (RAG)
elif mode == "Ask My Notes":
    st.subheader("📚 Ask Questions From Your Notes")
    st.write(
        "Ask a question about your uploaded PDF or text notes."
    )

    question = st.text_input(
        "Enter your question:",
        key="rag_question"
    )

    if st.button("Search My Notes"):
        if question.strip():
            with st.spinner("Searching your notes..."):
                result = rag_chain(question)

            st.subheader("💡 Answer")
            st.write(result["answer"])

            with st.expander("📄 View Sources"):
                if result["sources"]:
                    for i, (doc, distance) in enumerate(
                        result["sources"], 1
                    ):
                        st.markdown(f"**Source {i}**")

                        st.write(
                            f"File: {doc.metadata.get('source', 'Unknown')}"
                        )

                        st.write(
                            f"Page: {doc.metadata.get('page', 'N/A')}"
                        )

                        st.write("Retrieved text:")
                        st.write(doc.page_content)

                        st.divider()
                else:
                    st.info("No relevant sources found.")
        else:
            st.warning("Please enter a question.")

# Normal AI Chat
elif mode == "AI Chat":
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        st.chat_message(message["role"]).write(
            message["content"]
        )

    if prompt := st.chat_input(
        "Ask me anything you are studying"
    ):
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        st.chat_message("user").write(prompt)

        reply = get_llm().invoke(
            [SYSTEM] + st.session_state.messages
        ).content

        st.session_state.messages.append({
            "role": "assistant",
            "content": reply
        })

        st.chat_message("assistant").write(reply)
