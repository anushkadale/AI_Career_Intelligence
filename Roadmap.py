import streamlit as st

st.title("🛣 Career Roadmap Generator")

career = st.selectbox(
    "Choose Career",
    [
        "AI Engineer",
        "Data Scientist",
        "Data Analyst",
        "Machine Learning Engineer"
    ]
)

roadmaps = {

    "AI Engineer":[
        "Python",
        "Data Structures",
        "Machine Learning",
        "Deep Learning",
        "Computer Vision",
        "MLOps",
        "Deployment"
    ],

    "Data Scientist":[
        "Python",
        "Statistics",
        "SQL",
        "Pandas",
        "Machine Learning",
        "Data Visualization",
        "Projects"
    ],

    "Data Analyst":[
        "Excel",
        "SQL",
        "Power BI",
        "Tableau",
        "Python",
        "Analytics Projects"
    ],

    "Machine Learning Engineer":[
        "Python",
        "Machine Learning",
        "Deep Learning",
        "TensorFlow",
        "MLOps",
        "Deployment"
    ]
}

if st.button("Generate Roadmap"):

    st.subheader("Your Career Roadmap")

    for i, step in enumerate(roadmaps[career], start=1):

        st.success(f"Step {i}: {step}")