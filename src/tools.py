"""tools.py - the tools the agent can call.

Purpose:
    Keep tools apart from the agent, so adding one does not touch the loop.

Contents:
    search - placeholder that echoes the query; it searches nothing yet.

Used by:
    src/agent.py
"""

from langchain.tools import tool


@tool(description="Search for information.")
def search(query: str) -> str:
    """Search for information (placeholder: searches nothing yet).

    `description=` above is what the model reads, so this docstring can be
    written for developers without changing the prompt.

    Args:
        query: what to look for.

    Returns:
        A line echoing the query.
    """
    return f"Results for: {query}"
