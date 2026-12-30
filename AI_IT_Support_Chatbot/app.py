
import pandas as pd
import streamlit as st
import re
from pathlib import Path

# ----------------------------------
# STEP 1: Application configuration
# ----------------------------------

st.set_page_config(
    page_title="AI IT Support Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 IT Support Chatbot")
st.write(
    "Welcome! Ask me questions about common IT problems."
)

# ----------------------------------
# STEP 2: Load knowledge base
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "it_knowledge_base.csv"

try:
    knowledge_df = pd.read_csv(DATA_FILE).fillna("")
except FileNotFoundError:
    st.error("IT knowledge base file not found.")
    st.stop()

# ----------------------------------
# STEP 3: Search knowledge base
# ----------------------------------

def find_answer(user_question):

    question = user_question.lower()

    best_answer = None
    best_score = 0

    for _, row in knowledge_df.iterrows():

        keywords = [
            word.strip().lower()
            for word in row["Keywords"].split(",")
        ]

        score = 0

        for keyword in keywords:

            if re.search(
                r"\b" + re.escape(keyword) + r"\b",
                question
            ):
                score += 1

        if score > best_score:
            best_score = score
            best_answer = row["Answer"]

    if best_answer and best_score > 0:
        return best_answer

    return (
        "Sorry, I could not find a matching solution "
        "in the IT knowledge base. Please contact IT Support."
    )

# ----------------------------------
# STEP 4: Initialize chat history
# ----------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ----------------------------------
# STEP 5: Display chat history
# ----------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# ----------------------------------
# STEP 6: Accept employee question
# ----------------------------------

user_question = st.chat_input(
    "Describe your IT problem..."
)

if user_question:

    # Display employee question
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.write(user_question)

    # Generate chatbot response
    answer = find_answer(user_question)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.write(answer)

# ----------------------------------
# STEP 7: Show support categories
# ----------------------------------

st.sidebar.title("IT Support Categories")

categories = knowledge_df["Category"].unique()

for category in categories:
    st.sidebar.write("•", category)

st.sidebar.info(
    "For unresolved problems, contact your IT Support team."
)
