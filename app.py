import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import google.generativeai as genai

from ai_generator import (
    generate_notes,
    generate_quiz,
    generate_revision_plan
)

from weakness_tracker import (
    save_score,
    get_weak_topics
)

from adaptive_engine import (
    get_next_difficulty
)

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="AI Smart Learning Assistant",
    layout="wide"
)

st.title("🧠 AI Smart Learning Assistant")

# =====================================
# USER INPUT
# =====================================

student_name = st.text_input(
    "Enter Student Name"
)

topic = st.selectbox(
    "Select Topic",
    ["Python", "DBMS", "Operating System"]
)

difficulty = st.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)

# =====================================
# GENERATE NOTES
# =====================================

if st.button("Generate AI Notes"):

    with st.spinner(
        "Generating Notes..."
    ):

        try:

            notes = generate_notes(
                topic
            )

            st.subheader(
                "📘 AI Notes"
            )

            st.write(notes)

        except Exception as e:

            st.error(e)

# =====================================
# GENERATE QUIZ
# =====================================

if st.button("Generate AI Quiz"):

    with st.spinner(
        "Generating Quiz..."
    ):

        try:

            quiz = generate_quiz(
                topic,
                difficulty
            )

            st.session_state.quiz = quiz

            st.success(
                "Quiz Generated!"
            )

        except Exception as e:

            st.error(e)

# =====================================
# DISPLAY QUIZ
# =====================================

answers = []

if "quiz" in st.session_state:

    st.subheader("📝 Quiz")

    for i, q in enumerate(
        st.session_state.quiz
    ):

        st.write(
            f"### Q{i+1}. {q['question']}"
        )

        ans = st.radio(
            "Choose Answer",
            q["options"],
            key=f"q{i}"
        )

        answers.append(ans)

# =====================================
# SUBMIT QUIZ
# =====================================

if st.button("Submit Quiz"):

    if "quiz" not in st.session_state:

        st.warning(
            "Generate Quiz First"
        )

    else:

        correct = 0

        for i, q in enumerate(
            st.session_state.quiz
        ):

            if answers[i] == q["answer"]:

                correct += 1

        score = int(
            (correct / 5) * 100
        )

        st.success(
            f"Your Score: {score}%"
        )

        next_level = get_next_difficulty(
            score
        )

        save_score(
            topic,
            score,
            next_level
        )

        st.info(
            f"Next Difficulty: {next_level}"
        )

# =====================================
# WEAK TOPICS
# =====================================

weak_topics = get_weak_topics()

st.subheader("⚠ Weak Topics")

if not weak_topics.empty:

    st.dataframe(
        weak_topics
    )

    weak_topic = weak_topics.iloc[0]["topic"]

    if st.button(
        "Generate Revision Plan"
    ):

        plan = generate_revision_plan(
            weak_topic
        )

        st.subheader(
            "📅 AI Revision Plan"
        )

        st.write(plan)

else:

    st.success(
        "No weak topics detected."
    )

# =====================================
# ANALYTICS DASHBOARD
# =====================================

st.subheader(
    "📊 Performance Analytics"
)

conn = sqlite3.connect(
    "student.db"
)

query = """
SELECT topic,
AVG(score) as avg_score
FROM performance
GROUP BY topic
"""

chart_df = pd.read_sql(
    query,
    conn
)

if not chart_df.empty:

    fig = px.bar(
        chart_df,
        x="topic",
        y="avg_score",
        title="Average Performance"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info(
        "No performance data available."
    )