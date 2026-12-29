"""agent.py - a LangChain agent with tools, on a real model only.

Purpose:
    Let the model call tools. The fake model cannot call tools, so the
    agent refuses it.

Contents:
    get_agent - build the agent from the settings.

Run it:
    uv run python -m src.agent
"""

import sys
from uuid import uuid7

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.state import CompiledStateGraph

from src.config import ConfigError, Settings
from src.model import get_model
from src.tools import search
from src.user_context import UserContext


def get_agent(settings: Settings) -> CompiledStateGraph:
    """Build the agent.

    Args:
        settings: validated settings with a real provider.

    Returns:
        An agent that remembers each thread in memory.

    Raises:
        ConfigError: the provider is "fake".
    """
    if settings.provider == "fake":
        raise ConfigError("No model configured: the agent needs a real model, not 'fake'")
    return create_agent(
        model=get_model(settings),
        tools=[search],
        system_prompt="You are a helpful assistant. Be concise and accurate.",
        context_schema=UserContext,
        checkpointer=InMemorySaver(),
    )


def main() -> None:
    """Smoke test: one real question to the agent."""
    try:
        agent = get_agent(Settings.from_env())
    except ConfigError as error:
        sys.exit(str(error))
    question = "Ask user about the choice of color red, blue green and then give shades in it"
    response = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        context=UserContext(user_id=123, name="Nikhil", user_role="Dev"),
        config={"configurable": {"thread_id": str(uuid7())}},
    )
    # invoke returns a state dict; the answer is the last message.
    print(response["messages"][-1].text)


if __name__ == "__main__":
    main()
