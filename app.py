import streamlit as st
from recommender import recommend

st.title("🤖 AI Career Recommendation System")

skill = st.selectbox(
    "Select your skill",
    [
        "Python",
        "SQL",
        "AWS",
        "Docker",
        "Machine Learning",
        "PLC",
        "Linux",
        "HMI"
    ]
)

interest = st.selectbox(
    "Select your interest",
    [
        "Automation",
        "Cloud",
        "AI",
        "Data"
    ]
)

experience = st.selectbox(
    "Experience level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

if st.button("Recommend"):

    st.write("Selected values:")

    st.write(
        skill,
        interest,
        experience
    )

    results = recommend(
        skill,
        interest,
        experience
    )

    st.write(results)

    if results:

        st.success("Recommendations found!")

        for career, cert in results:

            st.write(f"Career: {career}")

            st.write(f"Certification: {cert}")

    else:

        st.warning("No recommendations found.")