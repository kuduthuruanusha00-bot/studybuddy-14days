

import streamlit as st

from studybuddy.chat import chat

from studybuddy.chains import (
    study_chain,
    make_flashcards,
    stuff_summarise,
    map_reduce_summarise
)

from studybuddy.loaders import load_all
from studybuddy.rag import rag_chain, get_sources

# Page settings
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="centered"
)

st.title("📚 StudyBuddy")
st.write("Your friendly AI study assistant!")

# Initialize session state
if "history" not in st.session_state:
    st.session_state.history = []

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
st.sidebar.title("StudyBuddy Menu")

mode = st.sidebar.radio(
    "Choose a mode:",
   [
    "Chat",
    "Explain",
    "Flashcards",
    "Summarise my notes",
    "Ask my notes"
]
)

# CHAT MODE
if mode == "Chat":

    st.subheader("💬 Chat with StudyBuddy")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask me anything you are studying")

    if prompt:
        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

        with st.chat_message("user"):
            st.write(prompt)

        with st.spinner("StudyBuddy is thinking..."):
            reply, st.session_state.history = chat(
                st.session_state.history, prompt
            )

        st.session_state.messages.append(
            {"role": "assistant", "content": reply}
        )

        with st.chat_message("assistant"):
            st.write(reply)


# EXPLAIN MODE
elif mode == "Explain":

    st.subheader("📖 Explain a Topic")

    topic = st.sidebar.text_input("Enter a topic")

    if st.sidebar.button("Explain"):
        if topic:
            with st.spinner("Preparing explanation..."):
                result = study_chain.invoke({
                    "level": "college",
                    "topic": topic
                })

            st.write(result)
        else:
            st.warning("Please enter a topic first.")


# FLASHCARDS MODE
elif mode == "Flashcards":

    st.subheader("🎯 Generate Flashcards")

    topic = st.sidebar.text_input("Enter a topic")

    if st.sidebar.button("Generate Flashcards"):
        if topic:
            with st.spinner("Creating flashcards..."):
                result = make_flashcards(topic)

            st.success(f"Flashcards about {result.topic}")

            for i, card in enumerate(result.cards, 1):
                with st.expander(f"Flashcard {i}: {card.question}"):
                    st.write("**Answer:**")
                    st.write(card.answer)

        else:
            st.warning("Please enter a topic first.")



# SUMMARISE MY NOTES MODE
elif mode == "Summarise my notes":

    st.subheader("📚 Summarise My Notes")

    st.write("Load your PDF and text documents and get AI summaries.")

    if st.button("Summarise my notes"):

        with st.spinner("Loading your documents..."):
            st.session_state.documents = load_all("data")

    if "documents" in st.session_state and st.session_state.documents:

        documents = st.session_state.documents

        st.success(f"Loaded {len(documents)} documents!")

        summary_type = st.radio(
            "Choose summarisation method:",
            ["Stuff", "Map-Reduce"]
        )

        if st.button("Generate Summary"):

            with st.spinner("StudyBuddy is summarising..."):

                if summary_type == "Stuff":
                    result = stuff_summarise(documents)
                else:
                    result = map_reduce_summarise(documents)

            st.subheader("✨ Your Summary")
            st.write(result)

    elif "documents" in st.session_state:
        st.warning("No documents found in the data folder.")


# ASK MY NOTES MODE
elif mode == "Ask my notes":

    st.subheader("📖 Ask My Notes")

    st.write(
        "Ask questions about your uploaded PDF and text documents."
    )

    question = st.text_input(
        "Enter your question:",
        placeholder="What is artificial intelligence?"
    )

    if st.button("Get Answer"):

        if question:

            with st.spinner("Searching your notes..."):

                answer = rag_chain.invoke(question)
                sources = get_sources(question)

            st.subheader("✨ StudyBuddy's Answer")

            st.write(answer)

            with st.expander("📚 View Sources"):

                if sources:
                    for source in sources:
                        st.write(f"**File:** {source['file']}")
                        st.write(f"**Page:** {source['page']}")
                else:
                    st.write("No sources found.")

        else:
            st.warning("Please enter a question.")
