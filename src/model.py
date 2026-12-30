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
from langchain_core.language_models.fake_chat_models import FakeChatModel
from langchain.messages import AIMessage, HumanMessage, SystemMessage
from src.config import ConfigError, settings


def get_model(model_name: str | None = None) -> BaseChatModel:
    """Build the chat model.

    Args:
        settings: validated settings.

    Returns:
        A model that always says "fake response" for provider "fake",
        otherwise the configured provider's model.
    """
    model_name = model_name or settings().model
    if model_name == "fake":
        return FakeChatModel()
    return init_chat_model(
        model=model_name,
        model_provider=settings().provider,
        api_key=settings().api_key,
        max_retries=2,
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
    history.append(HumanMessage(prompt))
    response = model.invoke(history)
    history.append(response)
    return response


def main() -> None:
    """Smoke test: ask two questions to show the history being resent."""
    try:
        model = get_model()
        history = [
            SystemMessage(
                "You are helpful assistant that answers user questions in simple way"
            ),
            HumanMessage("What is my name?"),
            AIMessage(
                content="I dont know your name, but i can remember once you tell"
            ),
            HumanMessage("My name is Nikhil"),
            AIMessage("I will remember your name is Nikhil"),
        ]
        response = ask(model, history, prompt="What is my name?")
        print(response.content)
        print("*" * 20)
    except ConfigError as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
