"""test_config.py - checks for the Settings class.

Purpose:
    With provider="openrouter", Settings must refuse missing values.
    It must never reveal the API key. (provider="fake" needs no key.)

Contents:
    One test per validation rule, and one for `repr`.

Run it:
    uv run pytest tests/test_config.py
"""

import pytest

from src.config import ConfigError, Settings


def test_missing_key_raises():
    """An empty API key is refused."""
    with pytest.raises(ConfigError):
        Settings(provider="openrouter", model="some/model", api_key="")


def test_missing_model_raises():
    """An empty model id is refused."""
    with pytest.raises(ConfigError):
        Settings(provider="openrouter", model="", api_key="sk-or-abcdefgh1234")


def test_repr_hides_the_key():
    """The API key never shows up in `repr`."""
    settings = Settings(
        provider="openrouter", model="some/model", api_key="sk-or-abcdefgh1234"
    )
    assert "abcdefgh1234" not in repr(settings)


def test_wrong_provider_raises():
    """An unknown provider is refused."""
    with pytest.raises(ConfigError, match="MODEL_PROVIDER"):
        Settings(provider="dsf", model="some/model", api_key="sk-or-abcdefgh1234")


def test_fake_model_config():
    """Provider "fake" needs no model or key."""
    settings = Settings(provider="fake")  # must not raise without a key or model

    assert settings.provider == "fake"


def test_missing_provider_raises():
    """There is no default provider."""
    with pytest.raises(ConfigError, match="No model configured"):
        Settings()
