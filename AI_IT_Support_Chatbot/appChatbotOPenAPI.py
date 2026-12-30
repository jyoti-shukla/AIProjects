
import os
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI


# --------------------------------------------------
# 1. Application configuration
# --------------------------------------------------

st.set_page_config(
    page_title="AI IT Support Chatbot",
    page_icon="💻",
    layout="centered"
)

st.title("💻 AI-Powered IT Support Chatbot")
st.write("Ask a question about common IT support issues.")

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "it_knowledge_base.csv"

load_dotenv(BASE_DIR / ".env")
api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("OPENAI_MODEL", "gpt-6-luna")


# --------------------------------------------------
# 2. Check API key and knowledge base
# --------------------------------------------------

if not api_key:
    st.error(
        "OpenAI API key not found. Please add "
        "OPENAI_API_KEY to your .env file."
    )
    st.stop()

if not CSV_FILE.exists():
    st.error("it_knowledge_base.csv was not found.")
    st.stop()

client = OpenAI(api_key=api_key)


@st.cache_data
def load_knowledge_base():
    df = pd.read_csv(CSV_FILE)

    required_columns = [
        "Category", "Question", "Keywords", "Answer"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing CSV columns: {', '.join(missing)}"
        )

    df = df.fillna("")
    return df


try:
    knowledge_base = load_knowledge_base()
except Exception as error:
    st.error(f"Could not load knowledge base: {error}")
    st.stop()


# --------------------------------------------------
# 3. Find relevant knowledge-base entries
# --------------------------------------------------

def find_relevant_articles(user_question, df, limit=3):

    question_words = set(
        re.findall(r"\b[a-z0-9]+\b", user_question.lower())
    )

    scored_articles = []

    for _, row in df.iterrows():

        searchable_text = " ".join([
            str(row["Category"]),
            str(row["Question"]),
            str(row["Keywords"])
        ]).lower()

        article_words = set(
            re.findall(r"\b[a-z0-9]+\b", searchable_text)
        )

        score = len(question_words.intersection(article_words))

        if score > 0:
            scored_articles.append((score, row))

    scored_articles.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return [
        item[1]
        for item in scored_articles[:limit]
    ]


# --------------------------------------------------
# 4. Generate AI response using the knowledge base
# --------------------------------------------------

def generate_ai_answer(user_question):

    relevant_articles = find_relevant_articles(
        user_question,
        knowledge_base
    )

    if relevant_articles:

        context = "\n\n".join(
            f"Category: {row['Category']}\n"
            f"Question: {row['Question']}\n"
            f"Answer: {row['Answer']}"
            for row in relevant_articles
        )

        knowledge_message = (
            "Relevant knowledge-base information:\n"
            + context
        )

    else:

        knowledge_message = (
            "No relevant knowledge-base article was found. "
            "Do not invent company-specific instructions. "
            "Tell the user that verified guidance is unavailable "
            "and recommend contacting IT Support."
        )

    instructions = """
    You are a professional IT Support Assistant.

    Follow these rules:

    1. Answer using only the supplied knowledge-base information.
    2. Explain the available troubleshooting steps clearly.
    3. Do not invent company policies or technical procedures.
    4. If no relevant knowledge-base information is provided,
       explain that verified guidance is unavailable and
       recommend contacting IT Support.
    5. Never ask for passwords, verification codes,
       or other authentication secrets.
    6. Keep responses polite, simple, and beginner-friendly.
    """

    response = client.responses.create(
        model=model_name,
        instructions=instructions,
        input=(
            knowledge_message
            + "\n\nUser question: "
            + user_question
        )
    )

    return response.output_text


# --------------------------------------------------
# 5. Display chat history
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --------------------------------------------------
# 6. Accept user questions
# --------------------------------------------------

user_question = st.chat_input(
    "Describe your IT issue..."
)

if user_question:

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):

        with st.spinner("AI is preparing your answer..."):

            try:
                answer = generate_ai_answer(user_question)

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:

                st.error(
                    "Unable to get an AI response. "
                    "Please check your API configuration "
                    "and try again."
                )

                st.caption(f"Technical details: {error}")
