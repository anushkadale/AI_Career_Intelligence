import streamlit as st

st.title("🎯 ATS Checker")

skills = st.multiselect(
    "Select Skills",
    [
        "Python",
        "Machine Learning",
        "SQL",
        "Power BI",
        "Cloud"
    ]
)

score = len(skills) * 20

st.metric(
    "ATS Score",
    f"{score}%"
)