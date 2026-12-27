
import streamlit as st

from studybuddy.chat import chat
from studybuddy.chains import study_chain, make_flashcards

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
    ["Chat", "Explain", "Flashcards"]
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
