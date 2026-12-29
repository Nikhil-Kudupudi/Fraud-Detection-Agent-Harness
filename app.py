"""app.py - a small chat page for the model.

Purpose:
    Type a question, see the answer, ask a follow-up. The conversation
    is remembered between questions.

Contents:
    A Streamlit script. Streamlit reruns it from the top on every input,
    so anything that must survive (the model and the chat history) lives
    in `st.session_state`.

Run it:
    uv run streamlit run app.py
"""

import streamlit as st

from src.config import ConfigError, Settings
from src.model import ask, get_model

st.title("Chat model")

# Build the model once per browser session, not once per rerun.
if "model" not in st.session_state:
    try:
        st.session_state["model"] = get_model(Settings.from_env())
    except ConfigError as error:
        st.error(str(error))
        st.stop()
    st.session_state["history"] = []
history: list[dict[str, str]] = st.session_state["history"]

# Redraw the past conversation. This list is also what the model receives,
# so the page and the model can never disagree.
for message in history:
    st.chat_message(message["role"]).markdown(message["content"])

if question := st.chat_input("Ask a question"):
    st.chat_message("user").markdown(question)
    with st.spinner("Thinking..."):
        answer = ask(st.session_state["model"], history, question)
    st.chat_message("assistant").markdown(answer)
