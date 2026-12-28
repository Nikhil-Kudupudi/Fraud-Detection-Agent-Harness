"""app.py - a small chat page for the model.

Purpose:
    Type a question, see the answer, ask a follow-up. The conversation
    is remembered between questions.

Contents:
    A Streamlit script. Streamlit reruns it from the top on every input,
    so anything that must survive (the ModelClient and its history)
    lives in `st.session_state`.

Run it:
    uv run streamlit run app.py
"""

import streamlit as st

from src.config import Settings
from src.model import ModelClient

st.title("Chat model")

# Build the client once per browser session, not once per rerun.
# (`setdefault` would build a new one on every rerun, so check the key.)
if "client" not in st.session_state:
    st.session_state["client"] = ModelClient(Settings.from_env())
client: ModelClient = st.session_state["client"]

# Redraw the past conversation. The client's history is the single source
# of truth, so the page and the model can never disagree.
for message in client.chat_history:
    st.chat_message(message["role"]).markdown(message["content"])

if question := st.chat_input("Ask a question"):
    st.chat_message("user").markdown(question)
    with st.spinner("Thinking..."):
        answer = client.ask(question)
    st.chat_message("assistant").markdown(answer)
