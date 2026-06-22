import streamlit as st
from utils.db import create_database

create_database()

st.set_page_config(
    page_title="AI Career Intelligence",
    layout="wide"
)

st.title("🚀 AI Career Intelligence Platform")

st.markdown("""
Welcome to the AI Career Intelligence Platform.

Use the sidebar to navigate.
""")

col1,col2,col3,col4 = st.columns(4)

col1.metric("ATS Score","88")
col2.metric("Skills","15")
col3.metric("Projects","8")
col4.metric("Certificates","12")