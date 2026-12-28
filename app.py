"""app.py - a one-question chat page for the model.

Purpose:
    Type a question, see the model's response in the browser.

Contents:
    A Streamlit script. Streamlit reruns it from the top on every input.

Run it:
    uv run streamlit run app.py
"""

import streamlit as st

from src.config import Settings
from src.model import ModelClient

st.title("Chat model")
messages = st.session_state.setdefault("messages", [])
# shortcut: one question at a time, no history; add st.session_state when follow-ups are needed
if question := st.chat_input("Ask a question"):
  
    st.chat_message("user").markdown(question)
    with st.spinner("Thinking..."):
        model = ModelClient(Settings.from_env())
        answer = model.ask(question)

    st.chat_message("assistant").markdown(answer)
    messages +=[
            {"role": "user", "content": question},
            {"role": "assistant", "content": answer}
        ]
