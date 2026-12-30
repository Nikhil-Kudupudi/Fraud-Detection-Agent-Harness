"""user_context.py - who is asking.

Purpose:
    Data passed to the agent with each run, not stored in the chat.

Contents:
    UserContext  - the asking user's id, name and role.
    default_user - a fixed user, until real users are passed in.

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


default_user = UserContext(user_id=231, name="Nikhil", user_role="Developer")
