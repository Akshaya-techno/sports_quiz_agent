import streamlit as st
from quiz_generator import generate_quiz

st.set_page_config(
    page_title="AI Sports Quiz Generator",
    page_icon="🏆",
    layout="centered"
)

st.title("🏆 AI Sports Quiz Generator")

st.markdown("""
Generate fact-based sports quizzes using:

- 📚 Retrieval-Augmented Generation (RAG)
- 🧠 ChromaDB Vector Database
- 🌐 Wikipedia Knowledge Retrieval
- 🤖 Groq Llama 3.3
""")
sport = st.selectbox(
    "Choose Sport",
    [
        "Cricket",
        "Football",
        "Basketball",
        "Tennis",
        "Badminton"
    ]
)

difficulty = st.selectbox(
    "Difficulty",
    [
        "Easy",
        "Medium",
        "Hard"
    ]
)

if st.button("🎯 Generate Quiz"):

    with st.spinner("Generating quiz..."):

        quiz = generate_quiz(
            sport,
            difficulty
        )

    st.success("Quiz generated successfully!")

    st.markdown(quiz)