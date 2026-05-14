import google.generativeai as genai
import json
import re

# =====================================
# GEMINI CONFIG
# =====================================

genai.configure(
    api_key="AIzaSyCUrYh93rlLRm8fUZ57lSgqrRN_iRjb3Ts"
)

model = genai.GenerativeModel(
    "gemini-2.0-flash"
)

# =====================================
# GENERATE NOTES
# =====================================

def generate_notes(topic):

    prompt = f"""
    Generate detailed study notes on {topic}.

    Include:
    1. Definition
    2. Types
    3. Advantages
    4. Important concepts
    5. Summary
    """

    response = model.generate_content(
        prompt
    )

    return response.text


# =====================================
# GENERATE QUIZ
# =====================================

def generate_quiz(topic, difficulty):

    prompt = f"""
    Generate 5 MCQ questions on {topic}.

    Difficulty Level: {difficulty}

    Return ONLY valid JSON.

    Example:
    [
      {{
        "question": "What is Python?",
        "options": [
            "Language",
            "DB",
            "OS",
            "Browser"
        ],
        "answer": "Language"
      }}
    ]
    """

    response = model.generate_content(
        prompt
    )

    raw_output = response.text

    cleaned_output = re.sub(
        r"```json|```",
        "",
        raw_output
    ).strip()

    quiz_data = json.loads(
        cleaned_output
    )

    return quiz_data


# =====================================
# REVISION PLAN
# =====================================

def generate_revision_plan(topic):

    prompt = f"""
    Create a 3-day revision plan for {topic}.

    Include:
    - Daily goals
    - Practice tasks
    - Revision tips
    """

    response = model.generate_content(
        prompt
    )

    return response.text