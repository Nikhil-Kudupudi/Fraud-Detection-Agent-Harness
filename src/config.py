"""config.py - the single place where settings are read.

Purpose:
    Read `.env` once, validate it, and hand the rest of the code a ready,
    read-only `Settings` object. No other file calls `os.getenv`.

Contents:
    ConfigError - raised when no usable model is configured.
    Settings    - frozen dataclass holding the settings.

Used by:
    src/model.py, app.py, tests/test_config.py
"""

import os
import pathlib
from dataclasses import dataclass, field

from dotenv import load_dotenv

ROOT_PATH = pathlib.Path(__file__).resolve().parents[1]


class ConfigError(Exception):
    """No usable model is configured."""


@dataclass(frozen=True)
class Settings:
    """Read-only settings for the harness.

    `@dataclass` writes `__init__`, `__repr__` and `__eq__` for us.
    `frozen=True` makes the object read-only after creation.

    Attributes:
        model: OpenRouter model id, e.g. "provider/model-name".
        api_key: OpenRouter API key. Hidden from `repr()` so it never
            ends up in logs or tracebacks.
        provider: "openrouter", or "fake" (no network, chat only). There is
            no default. `model` and `api_key` are only required for
            "openrouter".
    """

    model: str = ""
    api_key: str = field(default="", repr=False)
    provider: str = ""

    def __post_init__(self) -> None:
        """Validate the values; runs right after `__init__`.

        Raises:
            ConfigError: the provider is missing or unknown, or "openrouter" lacks
                a model or an API key.
        """
        if self.provider == "fake":
            return
        if not self.provider:
            raise ConfigError("No model configured: set MODEL_PROVIDER in .env")
        if self.provider != "openrouter":
            raise ConfigError("MODEL_PROVIDER must be 'fake' or 'openrouter'")
        if not (self.model and self.api_key):
            raise ConfigError(
                "No model configured: set MODEL and OPENROUTER_API_KEY in .env"
            )

    @classmethod
    def from_env(cls) -> Settings:
        """Build Settings from `.env` and the environment.

        A classmethod is an alternative constructor: `Settings.from_env()`
        reads the environment, while `Settings(model=..., api_key=...)` is
        still available for tests.

        Returns:
            The validated settings.

        Raises:
            ConfigError: a value is missing or not allowed.
        """
        load_dotenv(ROOT_PATH / ".env")
        return cls(
            model=os.getenv("MODEL", ""),
            api_key=os.getenv("OPENROUTER_API_KEY", ""),
            provider=os.getenv("MODEL_PROVIDER", ""),
        )


def settings() -> Settings:
    """Read fresh settings from the current environment (cheap; call freely).

    Returns:
        The validated settings.

    Raises:
        ConfigError: a value is missing or not allowed.
    """
    return Settings.from_env()
