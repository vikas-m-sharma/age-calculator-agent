from groq import Groq
from datetime import datetime
from age_tool import calculate_age
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq()


# ---------- 1. Extract DOB ----------
def extract_dob(user_input):

    prompt = f"""
    Extract date of birth from this sentence.
    Return only in format YYYY-MM-DD.
    If not present return NONE.

    Sentence: {user_input}
    """

    res = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    dob_text = res.choices[0].message.content.strip()

    if dob_text.lower() == "none":
        return None

    try:
        return datetime.strptime(dob_text, "%Y-%m-%d")
    except ValueError:
        return None


# ---------- 2. Age Tool ----------
def age_tool(user_input):

    dob = extract_dob(user_input)

    if dob is None:
        return "Sorry, I couldn't extract your date of birth."

    y, m, d = calculate_age(dob)
    return f"You are {y} years, {m} months, {d} days old 🎉"


# ---------- 3. General Chat ----------
def general_chat(user_input):

    res = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": user_input}]
    )

    return res.choices[0].message.content


# ---------- 4. Intent Classifier ----------
def classify_intent(user_input):

    prompt = f"""
    Classify this request into ONE intent:

    - age_question
    - general_chat

    Only return intent name.

    Sentence: {user_input}
    """

    res = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content.strip()


# ---------- 5. Super Agent ----------
def super_agent(user_input):

    intent = classify_intent(user_input)

    if intent == "age_question":
        return age_tool(user_input)

    return general_chat(user_input)