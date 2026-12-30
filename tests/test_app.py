"""test_app.py - checks that the chat page runs.

Purpose:
    Run app.py with the fake provider (no key, no network) and ask two
    questions.

Contents:
    test_chat_page_answers_and_redraws_history

Run it:
    uv run pytest tests/test_app.py
"""

import pytest
from streamlit.testing.v1 import AppTest


def test_chat_page_answers_and_redraws_history(monkeypatch: pytest.MonkeyPatch) -> None:
    """The second run redraws the first exchange and adds the new one."""
    monkeypatch.setenv("MODEL_PROVIDER", "fake")
    monkeypatch.setenv("MODEL", "provider/model-name")  # as in .env.example
    page = AppTest.from_file("../app.py", default_timeout=30).run()

    page.chat_input[0].set_value("first").run()
    page.chat_input[0].set_value("second").run()

    assert not page.exception
    assert [m.markdown[0].value for m in page.chat_message] == [
        "first",
        "fake response",
        "second",
        "fake response",
    ]
