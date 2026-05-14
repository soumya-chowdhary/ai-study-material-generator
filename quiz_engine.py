# app.py
# AI Quiz Generator + Weakness Tracker
# Streamlit Project

import streamlit as st
import google.generativeai as genai
import json
import re

# =========================================
# CONFIGURE GEMINI API
# =========================================

GEMINI_API_KEY = "AIzaSyBMaYV75krKBHgN54NXN2uuqDw1mu2o-lA"

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")

# =========================================
# STREAMLIT PAGE
# =========================================

st.set_page_config(
    page_title="AI Adaptive Quiz System",
    layout="wide"
)

st.title("🧠 AI Adaptive Quiz Generator")
st.write("Generate quizzes automatically from any topic")

# =========================================
# USER INPUT
# =========================================

topic = st.text_input("Enter Topic")

difficulty = st.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)

num_questions = st.slider(
    "Number of Questions",
    1,
    10,
    5
)

# =========================================
# GENERATE QUIZ BUTTON
# =========================================

if st.button("Generate Quiz"):

    with st.spinner("Generating AI Quiz..."):

        prompt = f"""
        Generate {num_questions} MCQ questions on the topic:
        {topic}

        Difficulty: {difficulty}

        Return ONLY valid JSON format.

        Format:
        [
          {{
            "question": "Question here",
            "options": ["A", "B", "C", "D"],
            "answer": "Correct Option"
          }}
        ]
        """

        response = model.generate_content(prompt)

        raw_output = response.text

        # =========================================
        # CLEAN JSON RESPONSE
        # =========================================

        cleaned_output = re.sub(r"```json|```", "", raw_output).strip()

        try:
            quiz_data = json.loads(cleaned_output)

            st.success("Quiz Generated Successfully!")

            # =========================================
            # STORE USER ANSWERS
            # =========================================

            user_answers = []

            # =========================================
            # DISPLAY QUESTIONS
            # =========================================

            for i, q in enumerate(quiz_data):

                st.subheader(f"Q{i+1}. {q['question']}")

                selected = st.radio(
                    "Choose Answer",
                    q["options"],
                    key=i
                )

                user_answers.append(selected)

            # =========================================
            # SUBMIT QUIZ
            # =========================================

            if st.button("Submit Quiz"):

                score = 0
                weak_topics = []

                for i, q in enumerate(quiz_data):

                    correct_answer = q["answer"]

                    if user_answers[i] == correct_answer:
                        score += 1

                    else:
                        weak_topics.append(q["question"])

                # =========================================
                # SHOW RESULTS
                # =========================================

                st.header("📊 Quiz Result")

                st.write(f"Score: {score}/{len(quiz_data)}")

                percentage = (score / len(quiz_data)) * 100

                st.write(f"Percentage: {percentage:.2f}%")

                # =========================================
                # PERFORMANCE ANALYSIS
                # =========================================

                if percentage >= 80:
                    st.success("Excellent Performance 🔥")

                elif percentage >= 50:
                    st.warning("Good, but needs improvement")

                else:
                    st.error("Weak Understanding Detected")

                # =========================================
                # WEAKNESS TRACKER
                # =========================================

                st.subheader("⚠ Weak Areas")

                if weak_topics:

                    for weak in weak_topics:
                        st.write("- ", weak)

                else:
                    st.write("No weak areas detected")

                # =========================================
                # AI ROADMAP GENERATOR
                # =========================================

                roadmap_prompt = f"""
                Student performed poorly in:
                {weak_topics}

                Create a short study roadmap
                with:
                1. Topics to revise
                2. Practice strategy
                3. Daily plan
                """

                roadmap_response = model.generate_content(
                    roadmap_prompt
                )

                st.subheader("📚 Personalized Study Roadmap")

                st.write(roadmap_response.text)

        except Exception as e:

            st.error("Error parsing AI response")
            st.code(raw_output)
            st.exception(e)