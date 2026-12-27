
import streamlit as st
from studybuddy.chat import chat
from studybuddy.chains import explain_chain, study_chain
from langchain_core.messages import HumanMessage
from studybuddy.chains import make_flashcards

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy")
st.caption("Your Personal AI Study Assistant")

st.sidebar.title("📚 StudyBuddy")
st.sidebar.write("Choose your learning mode")

mode = st.sidebar.radio(
    "Navigation",
    ["Chat", "Explain", "Flashcards"]
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if mode == "Chat":

    st.header("💬 Chat with StudyBuddy")
    st.write("Ask questions and learn with your AI study assistant.")

    for message in st.session_state.chat_history:
        if isinstance(message, HumanMessage):
            with st.chat_message("user"):
                st.write(message.content)

        elif message.type == "ai":
            with st.chat_message("assistant"):
                st.write(message.content)

    prompt = st.chat_input("Ask me anything you are studying")

    if prompt:
        with st.chat_message("user"):
            st.write(prompt)

        try:
            with st.spinner("StudyBuddy is thinking..."):
                reply, updated_history = chat(
                    st.session_state.chat_history,
                    prompt
                )

            st.session_state.chat_history = updated_history

            with st.chat_message("assistant"):
                st.write(reply)

        except Exception as e:
            st.error(f"Something went wrong: {e}")

elif mode == "Explain":

    st.header("📖 Explain a Topic")
    st.write("Enter any topic. StudyBuddy will explain it in simple English.")

    topic = st.text_input(
        "Enter your topic",
        placeholder="Example: Machine Learning"
    )

    if st.button("Generate Explanation"):

        if topic.strip():

            try:
                with st.spinner("Preparing your explanation..."):

                    explanation = explain_chain.invoke({
                        "topic": topic,
                        "level": "college"
                    })

                    points = study_chain.invoke({
                        "topic": topic,
                        "level": "college"
                    })

                st.subheader("📖 Simple Explanation")
                st.write(explanation)

                st.subheader("📝 Revision Points")
                st.markdown(points)

            except Exception as e:
                st.error(f"Something went wrong: {e}")

        else:
            st.warning("Please enter a topic first.")

elif mode == "Flashcards":

    st.header("🎴 Flashcards")
    st.write("Generate flashcards to practice your learning.")

