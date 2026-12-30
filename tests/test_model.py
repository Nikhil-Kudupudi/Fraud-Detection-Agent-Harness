"""test_model.py - checks for the model functions.

Purpose:
    The fake model answers without a key or network, and history
    accumulates.

Contents:
    test_fake_model_answers_and_keeps_history

Run it:
    uv run pytest tests/test_model.py
"""

from src.model import ask, get_model


def test_fake_model_answers_and_keeps_history():
    """Each question and reply is appended to the history."""
    model = get_model(model_name="fake")
    history: list[dict[str, str]] = []
    assert ask(model, history, "first").content == "fake response"
    ask(model, history, "second")

    assert [m.content for m in history] == [
        "first",
        "fake response",
        "second",
        "fake response",
    ]
