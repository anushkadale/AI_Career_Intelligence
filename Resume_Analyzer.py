import streamlit as st
from PyPDF2 import PdfReader

st.title("📄 Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    st.subheader("Resume Content")

    st.text_area(
        "",
        text,
        height=300
    )