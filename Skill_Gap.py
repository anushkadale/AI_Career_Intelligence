import streamlit as st

st.title("🧠 Skill Gap Analysis")

career = st.selectbox(
    "Select Career Goal",
    [
        "Data Scientist",
        "AI Engineer",
        "Data Analyst",
        "Machine Learning Engineer"
    ]
)

user_skills = st.multiselect(
    "Select Your Skills",
    [
        "Python",
        "SQL",
        "Pandas",
        "Machine Learning",
        "Deep Learning",
        "Statistics",
        "Power BI",
        "Tableau",
        "Cloud Computing"
    ]
)

required_skills = {
    "Data Scientist":[
        "Python",
        "SQL",
        "Pandas",
        "Machine Learning",
        "Statistics",
        "Power BI"
    ],
    "AI Engineer":[
        "Python",
        "Machine Learning",
        "Deep Learning",
        "Cloud Computing"
    ],
    "Data Analyst":[
        "SQL",
        "Power BI",
        "Tableau",
        "Python"
    ],
    "Machine Learning Engineer":[
        "Python",
        "Machine Learning",
        "Deep Learning",
        "Statistics"
    ]
}

if st.button("Analyze Skill Gap"):

    missing = []

    for skill in required_skills[career]:
        if skill not in user_skills:
            missing.append(skill)

    st.subheader("Missing Skills")

    if missing:
        for skill in missing:
            st.error(skill)
    else:
        st.success("No Skill Gap Found")