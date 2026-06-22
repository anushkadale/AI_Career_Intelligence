import streamlit as st
import random

st.title("🎤 AI Interview Preparation")

questions = [

    {
        "question":"What is Machine Learning?",
        "answer":"Machine Learning is a subset of AI that enables systems to learn from data."
    },

    {
        "question":"What is Overfitting?",
        "answer":"When a model performs well on training data but poorly on new data."
    },

    {
        "question":"What is SQL?",
        "answer":"SQL is used for managing and querying databases."
    },

    {
        "question":"What is Deep Learning?",
        "answer":"A subset of ML based on neural networks."
    }

]

if st.button("Generate Question"):

    q = random.choice(questions)

    st.subheader(q["question"])

    if st.checkbox("Show Answer"):
        st.success(q["answer"])