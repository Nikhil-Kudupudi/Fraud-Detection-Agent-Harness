"""agent.py - a LangChain agent with tools.

Purpose:
    Let the model call tools and remember each conversation thread.
    Meant for a real model: the fake model cannot call tools.

Contents:
    get_agent - build the agent.
    ask_agent - send one prompt, log token usage and cost, return the answer.

Run it:
    uv run python -m src.agent
"""

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.state import CompiledStateGraph

from model import get_model
from tools import search
from user_context import default_user
from utils.logger import logger


def get_agent(model_name: str | None = None) -> CompiledStateGraph:
    """Build the agent.

    Args:
        model_name: model id to use. None means the `MODEL` setting.

    Returns:
        An agent with the `search` tool that keeps each thread in memory.
        The memory lasts only as long as the returned object.

    Raises:
        ConfigError: the settings in `.env` are invalid.
    """

    return create_agent(
        model=get_model(model_name),
        tools=[search],
        system_prompt="You are a helpful assistant. Be concise and accurate answer what yo know from converstation",
        context_schema=default_user,
        checkpointer=InMemorySaver(),
    )


def ask_agent(prompt: str, config: dict):
    """Ask a newly built agent one question.

    Token usage and cost of the last model reply are logged.

    Args:
        prompt: the user's question.
        config: LangGraph run config, e.g. {"configurable": {"thread_id": "1"}}.

    Returns:
        The text of the agent's last message.

    Raises:
        ConfigError: the settings in `.env` are invalid.
    """
    agent = get_agent()
    response = agent.invoke(
        {"messages": [{"role": "user", "content": prompt}]}, config=config
    )
    latest_msg = response["messages"][-1]
    token_usage = latest_msg.usage_metadata
    # print(response["messages"][-1])
    logger.info(
        f"Token usage:  input_tokens: {token_usage['input_tokens']}, output_tokens: {token_usage['output_tokens']}, total_tokens: {token_usage['total_tokens']} "
    )
    cost = latest_msg.response_metadata["cost"]
    logger.info(f"Last response cost: {cost}")
    return latest_msg.content


if __name__ == "__main__":
    config = {"configurable": {"thread_id": "123"}}
    prompt = "Can you tell me something short"
    response = ask_agent(prompt=prompt, config=config)
    print(response)
