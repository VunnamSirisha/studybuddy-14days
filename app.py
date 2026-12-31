
import streamlit as st

from langchain_core.messages import HumanMessage, AIMessage

from studybuddy.chat import chat
from studybuddy.chains import (
    explain_chain,
    study_chain,
    summarise_chain
)
from studybuddy.loaders import load_all
from studybuddy.rag import rag_chain, get_relevant_sources


st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy AI")
st.caption("Your Personal AI Learning Assistant")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "messages" not in st.session_state:
    st.session_state.messages = []

if "rag_answer" not in st.session_state:
    st.session_state.rag_answer = None

if "rag_question" not in st.session_state:
    st.session_state.rag_question = ""


mode = st.sidebar.selectbox(
    "Choose a Mode",
    [
        "AI Chat",
        "Explain Topic",
        "Flashcards",
        "Summarise My Notes",
        "Ask My Notes"
    ]
)


# AI CHAT
if mode == "AI Chat":

    st.header("💬 AI Chat")

    for message in st.session_state.chat_history:
        if isinstance(message, HumanMessage):
            with st.chat_message("user"):
                st.write(message.content)

        elif isinstance(message, AIMessage):
            with st.chat_message("assistant"):
                st.write(message.content)

    user_input = st.chat_input("Ask StudyBuddy anything...")

    if user_input:
        with st.chat_message("user"):
            st.write(user_input)

        with st.spinner("Thinking..."):
            reply, updated_history = chat(
                st.session_state.chat_history,
                user_input
            )

        st.session_state.chat_history = updated_history

        with st.chat_message("assistant"):
            st.write(reply)


# EXPLAIN TOPIC
elif mode == "Explain Topic":

    st.header("📖 Explain a Topic")

    topic = st.text_input("Enter a topic")

    level = st.selectbox(
        "Choose your learning level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("Explain"):

        if topic.strip():

            with st.spinner("Preparing explanation..."):

                result = explain_chain.invoke({
                    "topic": topic,
                    "level": level
                })

            st.subheader("Explanation")
            st.write(result)


# FLASHCARDS
elif mode == "Flashcards":

    st.header("🃏 Flashcard Generator")

    topic = st.text_input("Enter a topic for flashcards")

    if st.button("Generate Flashcards"):

        if topic.strip():

            with st.spinner("Creating flashcards..."):

                result = study_chain.invoke({
                    "topic": topic,
                    "level": "Beginner"
                })

            st.subheader("Study Material")
            st.write(result)


# SUMMARISE MY NOTES

elif mode == "Ask My Notes":

    st.header("📚 Ask My Notes")

    st.write(
        "Ask questions from your study materials. "
        "StudyBuddy retrieves relevant information from your notes."
    )

    question = st.text_input(
        "Enter your question",
        key="rag_question"
    )

    if st.button("🔍 Find Answer"):

        if question.strip():

            with st.spinner("Searching your notes..."):

                answer = rag_chain.invoke(question)

                sources = get_relevant_sources(question)

            st.subheader("💡 Answer")
            st.write(answer)

            with st.expander("📄 View Sources and References"):

                if sources:

                    for source in sources:

                        st.write(
                            f"**Filename:** {source['filename']}"
                        )

                        if source["page"] is not None:
                            st.write(
                                f"**Page:** {source['page']}"
                            )
                        else:
                            st.write(
                                "**Page:** Not available (TXT file)"
                            )

                        st.divider()

                else:
                    st.warning("No source documents were retrieved.")

        else:
            st.warning("Please enter a question.")



# ASK MY NOTES - RAG
elif mode == "Ask My Notes":

    st.header("📚 Ask My Notes")

    st.write(
        "Ask questions from your uploaded study materials. "
        "StudyBuddy will retrieve relevant information and answer from your notes."
    )

    question = st.text_input(
        "Enter your question",
        key="rag_question"
    )

    if st.button("🔍 Find Answer"):

        if question.strip():

            with st.spinner("Searching your notes and generating answer..."):

                answer = rag_chain.invoke(question)

                st.session_state.rag_answer = answer

            st.subheader("💡 Answer")

            st.write(st.session_state.rag_answer)

            with st.expander("📄 View Sources and References"):

                st.write(st.session_state.rag_answer)

        else:
            st.warning("Please enter a question.")
            
    elif st.session_state.rag_answer:
        st.subheader("💡 Previous Answer")
        st.write(st.session_state.rag_answer)



