"""tools.py - the tools the agent can call.

Purpose:
    Keep tools apart from the agent, so adding one does not touch the loop.

Contents:
    search - placeholder that echoes the query; it searches nothing yet.

Used by:
    src/agent.py
"""

from langchain.tools import tool


@tool
def search(query: str) -> str:
    """Search for information."""
    return f"Results for: {query}"
