"""model.py - the chat model, behind one small class.

Purpose:
    Wrap the fake or OpenRouter model so the rest of the code calls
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
from src.fake_model import FakeChatModel

DEFAULT_PROMPT = "Which skills are more preferred in the AI era?"


class ModelClient:
    """Ask a question, get text back.

    Args:
        settings: validated settings (model id and API key).
    """

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.chat_history = []

    def __repr__(self) -> str:
        """Dunder for debugging: shows the model id, never the key."""
        return f"ModelClient(model={self.settings.model!r})"
    
    
        

    
    @cached_property
    def _llm(self):
        """The LangChain model, built on first use and then cached.

        `cached_property` = a `@property` that runs once and remembers
        the result, so constructing a ModelClient costs nothing.
        """
        if self.settings.provider == "fake":
            return FakeChatModel()
        return init_chat_model(
            model=self.settings.model,
            model_provider=self.settings.provider,
            api_key=self.settings.api_key,
        )
        

    def ask(self, prompt: str) -> str:
        """Send one prompt and return the answer as plain text."""
        self.chat_history.append({"role": "user", "content": prompt})
        print(f"--- sent ({len(self.chat_history)} messages) ---")
        for message in self.chat_history:
            print(f"{message['role']}: {message['content']}")
        response= self._llm.invoke(self.chat_history).text
        print(f"--- answer ---\n{response}\n")
       
        self.chat_history.append({"role": "assistant", "content": response})
        return response


def main() -> None:
    """Smoke test: ask two questions to show the history being resent."""
    settings = Settings.from_env()
    client = ModelClient(settings)
    print(settings)
    print(client)
    # client.ask(DEFAULT_PROMPT)
    # client.ask("Which of those should I learn first?")


if __name__ == "__main__":
    main()
