import time

import pandas as pd
import streamlit as st

from github_api import get_user, get_repositories
from analyzer import analyze


st.set_page_config(
    page_title="DevDNA AI",
    page_icon="🚀",
    layout="wide"
)


st.markdown("""
<style>

html, body, [data-testid="stAppViewContainer"]{
    background:#0d1117;
    color:white;
}

.block-container{
    padding-top:2rem;
    max-width:1100px;
}

h1,h2,h3,h4{
    color:white;
}

div.stButton > button{
    width:100%;
    height:55px;
    border-radius:15px;
    border:none;
    background:linear-gradient(90deg,#2563eb,#7c3aed);
    color:white;
    font-size:18px;
    font-weight:bold;
}

div.stButton > button:hover{
    background:linear-gradient(90deg,#1d4ed8,#6d28d9);
}

[data-testid="metric-container"]{
    background:#161b22;
    border-radius:15px;
    padding:18px;
    border:1px solid #30363d;
}

</style>
""", unsafe_allow_html=True)


st.title("🚀 DevDNA AI")

st.caption(
    "AI Powered GitHub Profile Analyzer"
)

username = st.text_input(
    "GitHub Username",
    placeholder="e.g. torvalds"
)
if st.button("Analyze 🚀"):

    if not username:
        st.warning("Please enter a GitHub username.")
        st.stop()

    try:

        with st.spinner("🧬 Analyzing GitHub Profile..."):
            time.sleep(1)

            user = get_user(username)
            repos = get_repositories(username)
            result = analyze(user, repos)

        st.success("Analysis Complete 🎉")

        st.image(
            user["avatar_url"],
            width=120
        )

        st.header(
            user.get("name") or user["login"]
        )

        if user.get("bio"):
            st.caption(user["bio"])

        left, right = st.columns([1, 1])

        with left:

            st.metric(
                "Developer Score",
                result["dev_score"]
            )

            st.metric(
                "Grade",
                result["grade"]
            )

            st.metric(
                "Level",
                result["level"]
            )

        with right:

            st.metric(
                "Followers",
                user["followers"]
            )

            st.metric(
                "Repositories",
                user["public_repos"]
            )

            st.metric(
                "Stars",
                result["total_stars"]
            )

        st.subheader("📊 Profile Score")

        st.progress(
            result["profile_score"] / 100
        )

        st.write(
            f"### {result['profile_score']} / 100"
        )
        st.divider()

        st.subheader("💻 Languages")

        languages = pd.DataFrame(
            result["languages"].items(),
            columns=["Language", "Projects"]
        )

        if not languages.empty:
            st.bar_chart(
                languages.set_index("Language")
            )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("🏆 Achievements")

            for item in result["achievements"]:
                st.success(item)

        with col2:

            st.subheader("📚 Learning Path")

            for item in result["learning_path"]:
                st.info(item)

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("💪 Strengths")

            for item in result["strengths"]:
                st.success(item)

        with col2:

            st.subheader("📈 Improvements")

            for item in result["weaknesses"]:
                st.warning(item)

        st.divider()

        st.subheader("🤖 AI Summary")

        st.info(result["summary"])

        st.divider()

        st.caption("Made with ❤️ by Ala")
    except Exception as e:
        st.error(str(e))
