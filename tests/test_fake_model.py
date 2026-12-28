"""test_fake_model.py - checks for the offline fake model.

Purpose:
    The fake model must answer without a key or network, with a fixed text,
    so other tests can rely on it.
"""

from src.fake_model import FakeChatModel


def test_fake_model_returns_fixed_answer():
    answer = FakeChatModel().invoke("Is this transaction fraudulent?")
    assert answer.content == "fake response"
