import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Career Analytics")

data = pd.DataFrame({

    "Category":[
        "Python",
        "ML",
        "DL",
        "SQL",
        "Power BI"
    ],

    "Level":[
        95,
        90,
        80,
        85,
        75
    ]
})

st.subheader("Skill Distribution")

fig1 = px.pie(
    data,
    names="Category",
    values="Level",
    hole=0.5
)

fig1.update_layout(
    height=400,
    width=500
)

st.plotly_chart(fig1)

st.subheader("Skill Levels")

fig2 = px.bar(
    data,
    x="Category",
    y="Level"
)

fig2.update_layout(
    height=400
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.subheader("Career Growth")

growth = pd.DataFrame({

    "Year":[
        2023,
        2024,
        2025,
        2026
    ],

    "Skills":[
        2,
        5,
        9,
        15
    ]
})

fig3 = px.line(
    growth,
    x="Year",
    y="Skills",
    markers=True
)

st.plotly_chart(
    fig3,
    use_container_width=True
)