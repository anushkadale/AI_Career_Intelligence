import streamlit as st
import pandas as pd

st.title("🎓 Certification Tracker")

if "certifications" not in st.session_state:
    st.session_state.certifications = []

with st.form("cert_form"):

    cert = st.text_input("Certification Name")

    platform = st.text_input("Platform")

    date = st.date_input("Issue Date")

    submit = st.form_submit_button("Add")

    if submit:

        st.session_state.certifications.append({
            "Certification": cert,
            "Platform": platform,
            "Date": date
        })

        st.success("Certification Added")

if st.session_state.certifications:

    df = pd.DataFrame(
        st.session_state.certifications
    )

    st.dataframe(df, use_container_width=True)