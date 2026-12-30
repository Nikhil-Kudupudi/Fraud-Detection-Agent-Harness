"""config.py - the single place where settings are read.

Purpose:
    Read `.env` once, validate it, and hand the rest of the code a ready,
    read-only `Settings` object. No other file calls `os.getenv`.

Contents:
    ConfigError - raised when a setting is missing.
    Settings    - frozen dataclass holding the settings.

Used by:
    src/model.py
"""

import os
import pathlib
from dataclasses import dataclass, field

from dotenv import load_dotenv

ROOT_PATH = pathlib.Path(__file__).resolve().parents[1]


class ConfigError(Exception):
    """A required setting is missing or empty."""


@dataclass(frozen=True)
class Settings:
    """Read-only settings for the harness.

    `@dataclass` writes `__init__`, `__repr__` and `__eq__` for us.
    `frozen=True` makes the object read-only after creation.

    Attributes:
        model: OpenRouter model id, e.g. "provider/model-name".
        api_key: OpenRouter API key. Hidden from `repr()` so it never
            ends up in logs or tracebacks.
        provider: "fake" (default, no network) or "openrouter". `model`
            and `api_key` are only required for "openrouter".
    """

    model: str = ""
    api_key: str = field(default="", repr=False)
    provider: str = "fake"
    # No type hint: an annotated name would become a dataclass field.
    VALID_PROVIDERS = ("openrouter", "fake")
    def __repr__(self) -> str:
        return f"Settings(provider={self.provider!r}, model={self.model!r})"

    def __str__(self) -> str:
        return (
            f"Model provider: {self.provider}\n"
            f"Model name: {self.model}\n"
            f"API key: ****-hidden"
        )

    def __post_init__(self) -> None:
        """Runs right after `__init__`: validate the values."""
        if self.provider == "fake":
            return
        if self.provider not in self.VALID_PROVIDERS:
            raise ConfigError("MODEL_PROVIDER must be 'fake' or 'openrouter'")
        if not self.model:
            raise ConfigError("MODEL is missing in .env")
        if not self.api_key:
            raise ConfigError("OPENROUTER_API_KEY is missing in .env")

    @property
    def masked_key(self) -> str:
        """Safe-to-print version of the key, e.g. 'sk-o...f3a9'."""
        return f"{self.api_key[:4]}...{self.api_key[-4:]}"

    @classmethod
    def from_env(cls) -> "Settings":
        """Build Settings from `.env` and the environment.

        A classmethod is an alternative constructor: `Settings.from_env()`
        reads the environment, while `Settings(model=..., api_key=...)` is
        still available for tests.
        """
        load_dotenv(ROOT_PATH / ".env")
        return cls(
            model=os.getenv("MODEL", ""),
            api_key=os.getenv("OPENROUTER_API_KEY", ""),
            provider=os.getenv("MODEL_PROVIDER") or "fake",
        )
