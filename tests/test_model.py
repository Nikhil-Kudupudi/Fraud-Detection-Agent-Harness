"""test_model.py - checks for the model functions and the agent guard.

Purpose:
    The fake model answers without a key or network, history accumulates,
    and the agent refuses the fake model.
"""

import pytest

from src.agent import get_agent
from src.config import ConfigError, Settings
from src.model import ask, get_model


def test_fake_model_answers_and_keeps_history():
    model = get_model(Settings(provider="fake"))
    history: list[dict[str, str]] = []

    assert ask(model, history, "first") == "fake response"
    ask(model, history, "second")

    assert [m["content"] for m in history] == ["first", "fake response", "second", "fake response"]


def test_agent_refuses_fake_model():
    with pytest.raises(ConfigError, match="real model"):
        get_agent(Settings(provider="fake"))
