import streamlit as st

st.title("🚀 Project Recommendations")

skills = st.multiselect(
    "Select Skills",
    [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "SQL",
        "Power BI",
        "Cloud Computing"
    ]
)

if st.button("Recommend Projects"):

    recommendations = []

    if "Machine Learning" in skills:
        recommendations.append("Student Performance Predictor")
        recommendations.append("AI Resume Analyzer")

    if "Deep Learning" in skills:
        recommendations.append("Face Recognition System")
        recommendations.append("AI Image Classifier")

    if "SQL" in skills:
        recommendations.append("Sales Analytics Dashboard")

    if "Power BI" in skills:
        recommendations.append("Business Intelligence Dashboard")

    if "Cloud Computing" in skills:
        recommendations.append("Cyber Secure Cloud Storage")

    if "Python" in skills:
        recommendations.append("AI Smart Library")

    st.subheader("Recommended Projects")

    for project in recommendations:
        st.success(project)