
import streamlit as st
from studybuddy.llm import get_llm
from studybuddy.chains import study_chain, make_flashcards, summarise_chain

st.set_page_config(page_title="StudyBuddy", page_icon="📚")

SYSTEM = {
    "role": "system",
    "content": "You are StudyBuddy, a friendly and patient study helper. Explain topics in simple words."
}

st.title("📚 StudyBuddy")
st.write("Your personal AI study assistant!")

# Sidebar
st.sidebar.title("StudyBuddy Tools")

topic = st.sidebar.text_input("Enter a study topic")

if st.sidebar.button("Explain"):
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

if st.sidebar.button("Flashcards"):
    if topic:
        with st.spinner("Creating flashcards..."):
            result = make_flashcards(topic)

        st.subheader(f"📝 Flashcards: {topic}")

        for i, card in enumerate(result.cards, 1):
            with st.expander(f"Card {i}: {card.question}"):
                st.write(card.answer)
    else:
        st.warning("Please enter a topic.")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything you are studying"):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    st.chat_message("user").write(prompt)

    reply = get_llm().invoke(
        [SYSTEM] + st.session_state.messages
    ).content

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    st.chat_message("assistant").write(reply)
from pathlib import Path


# Document summarisation
if st.sidebar.button("Summarise My Notes"):
    from studybuddy.loaders import load_all

    with st.spinner("Loading and summarising your notes..."):
        documents = load_all("data")

        if documents:
            text = "\n\n".join(
                doc.page_content for doc in documents
            )

            summary = summarise_chain.invoke({"text": text[:12000]})

            st.subheader("?? Your Notes Summary")
            st.write(summary)
        else:
            st.warning("No PDF or text documents found in data folder.")
