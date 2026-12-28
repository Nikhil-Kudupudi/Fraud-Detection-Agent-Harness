"""app.py - a chat page for the model.

Purpose:
    Chat with the model in the browser; follow-up questions keep the history.

Contents:
    A Streamlit script. Streamlit reruns it from the top on every input.

Run it:
    uv run streamlit run app.py
"""

import streamlit as st

from src.config import Settings
from src.model import ModelClient

st.title("Chat model")
# session_state survives reruns, so the client and its chat_history live as long as the browser tab
if "model" not in st.session_state:
    st.session_state.model = ModelClient(Settings.from_env())
model = st.session_state.model

for message in model.chat_history:
    st.chat_message(message["role"]).markdown(message["content"])

if question := st.chat_input("Ask a question"):
    st.chat_message("user").markdown(question)
    with st.spinner("Thinking..."):
        answer = model.ask(question)
    st.chat_message("assistant").markdown(answer)
