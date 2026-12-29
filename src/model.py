"""model.py - build the chat model and ask it questions.

Purpose:
    The one place that turns `Settings` into a LangChain model. The chat
    page and the agent both use it.

Contents:
    get_model - the fake or OpenRouter model for the settings.
    ask       - send a question with its history, get text back.

Run it:
    uv run python -m src.model
"""

import sys

from langchain.chat_models import init_chat_model
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.language_models.fake_chat_models import FakeListChatModel

from src.config import ConfigError, Settings


def get_model(settings: Settings) -> BaseChatModel:
    """Build the chat model.

    Args:
        settings: validated settings.

    Returns:
        A model that always says "fake response" for provider "fake",
        otherwise the configured provider's model.
    """
    if settings.provider == "fake":
        return FakeListChatModel(responses=["fake response"])
    return init_chat_model(
        model=settings.model,
        model_provider=settings.provider,
        api_key=settings.api_key,
    )


def ask(model: BaseChatModel, history: list[dict[str, str]], prompt: str) -> str:
    """Send one prompt, with everything said before it.

    Args:
        model: the chat model.
        history: past messages; the question and answer are appended to it.
        prompt: the new question.

    Returns:
        The answer as plain text.
    """
    history.append({"role": "user", "content": prompt})
    print(f"--- sent ({len(history)} messages) ---")
    for message in history:
        print(f"{message['role']}: {message['content']}")
    answer = model.invoke(history).text
    print(f"--- answer ---\n{answer}\n")
    history.append({"role": "assistant", "content": answer})
    return answer


def main() -> None:
    """Smoke test: ask two questions to show the history being resent."""
    try:
        model = get_model(Settings.from_env())
    except ConfigError as error:
        sys.exit(str(error))
    history: list[dict[str, str]] = []
    ask(model, history, "Which skills are more preferred in the AI era?")
    ask(model, history, "Which of those should I learn first?")


if __name__ == "__main__":
    main()
