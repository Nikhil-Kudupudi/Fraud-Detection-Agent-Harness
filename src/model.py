"""model.py - the chat model, behind one small class.

Purpose:
    Wrap the OpenRouter model so the rest of the code calls
    `ModelClient.ask("question")` and gets text back. Nothing else
    needs to know about LangChain or OpenRouter.

Contents:
    ModelClient - builds the model lazily and answers prompts.

Run it:
    uv run python -m src.model
"""

from functools import cached_property

from langchain.chat_models import init_chat_model

from src.config import Settings

DEFAULT_PROMPT = "Which skills are more preferred in the AI era?"


class ModelClient:
    """Ask a question, get text back.

    Args:
        settings: validated settings (model id and API key).
    """

    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def __repr__(self) -> str:
        """Dunder for debugging: shows the model id, never the key."""
        return f"ModelClient(model={self.settings.model!r})"
    
    @cached_property
    def _llm(self):
        """The LangChain model, built on first use and then cached.

        `cached_property` = a `@property` that runs once and remembers
        the result, so constructing a ModelClient costs nothing.
        """
        return init_chat_model(
            model=self.settings.model,
            model_provider="openrouter",
            api_key=self.settings.api_key,
        )

    def ask(self, prompt: str) -> str:
        """Send one prompt and return the answer as plain text."""
        return self._llm.invoke(prompt).text


def main() -> None:
    """Smoke test: load settings, ask one question, print the answer."""
    client = ModelClient(Settings.from_env())
    print(client)
    print(client.ask(DEFAULT_PROMPT))


if __name__ == "__main__":
    main()
