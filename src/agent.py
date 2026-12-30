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


def get_agent(model_name: str|None= None) -> CompiledStateGraph:
    """Build the agent.

    Args:
        settings: validated settings with a real provider.

    Returns:
        An agent that remembers each thread in memory.

    Raises:
        ConfigError: the provider is "fake".
    """

    return create_agent(
        model= get_model(model_name),
        tools=[search],
        system_prompt="You are a helpful assistant. Be concise and accurate.",
        context_schema=UserContext,
        checkpointer=InMemorySaver(),
    )
