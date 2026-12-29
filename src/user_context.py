"""user_context.py - who is asking.

Purpose:
    Data passed to the agent with each run, not stored in the chat.

Contents:
    UserContext - the asking user's id, name and role.

Used by:
    src/agent.py
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class UserContext:
    """The user behind one agent run.

    Attributes:
        user_id: numeric id.
        name: display name.
        user_role: role, e.g. "Dev".
    """

    user_id: int
    name: str
    user_role: str
