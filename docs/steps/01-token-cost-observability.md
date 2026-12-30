# 01 - Token cost observability (in progress)

**Where it fits:** the Model and Agent layers.

## What was built so far
- `ModelClient` and the hand-written fake model were replaced by two functions, `get_model` and `ask`, plus LangChain's `FakeListChatModel`.
- A first agent with a placeholder `search` tool and in-memory threads. It refuses the fake model.
- No default provider: a missing provider, model or key gives "No model configured".

Token measurement is not built yet.

## Try it
```bash
MODEL_PROVIDER=fake uv run python -m src.model
uv run python -m src.agent        # needs a real model
uv run pytest -q
```

## What breaks next
- **Cost:** history is resent every turn and nothing measures it.
- **No knowledge:** `search` only echoes the query.
