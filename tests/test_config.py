"""test_config.py - checks for the Settings class.

Purpose:
    With provider="openrouter", Settings must refuse missing values.
    It must never reveal the API key. (provider="fake" needs no key.)
"""

import pytest

from src.config import ConfigError, Settings


def test_missing_key_raises():
    with pytest.raises(ConfigError):
        Settings(provider="openrouter", model="some/model", api_key="")


def test_missing_model_raises():
    with pytest.raises(ConfigError):
        Settings(provider="openrouter", model="", api_key="sk-or-abcdefgh1234")


def test_repr_hides_the_key():
    settings = Settings(
        provider="openrouter", model="some/model", api_key="sk-or-abcdefgh1234"
    )
    assert "abcdefgh1234" not in repr(settings)


def test_wrong_provider_raises():
    with pytest.raises(ConfigError, match="MODEL_PROVIDER"):
        Settings(provider="dsf", model="some/model", api_key="sk-or-abcdefgh1234")


def test_fake_model_config():
    settings = Settings(provider="fake")  # must not raise without a key or model

    assert settings.provider == "fake"


def test_missing_provider_raises():
    with pytest.raises(ConfigError, match="No model configured"):
        Settings()
