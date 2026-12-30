# Fraud-Detection-Agent-Harness

Extension of [Fraud-Detection-System](https://github.com/Nikhil-Kudupudi/Fraud-Detection-System). The goal is an agent that reads its gold tables and answers business questions about fraud. The repo is built step by step, one branch per step.

## Current step: `01-token-cost-observability`

A chat model with conversation history, and a first agent with a placeholder tool. No data and no token measurement yet.

What exists:
- **Settings:** `src/config.py` reads `.env` once and validates it.
- **Model:** `src/model.py` has `get_model` (OpenRouter or fake) and `ask`, which sends the chat history with each question. The fake model answers `"fake response"` with no key and no network.
- **Agent:** `src/agent.py` builds a LangChain agent with the `search` placeholder tool from `src/tools.py`. It needs a real model; `fake` is refused.
- **Chat page:** `app.py` is a small Streamlit chat that remembers the conversation.
- **Tests:** `tests/` has pytest tests for settings, the model functions and the agent's refusal of `fake`.

Details: [docs/steps/00-setup.md](docs/steps/00-setup.md). Diagram: [docs/architecture.md](docs/architecture.md).

## Run it

Requires Python 3.14 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
cp .env.example .env              # then edit it
uv run python -m src.model        # two questions in the terminal
uv run python -m src.agent        # one question to the agent (real model only)
uv run streamlit run app.py       # chat page in the browser
uv run pytest -q                  # tests, no network
uv run ruff check .               # lint
```

| `.env` key | Meaning |
| --- | --- |
| `MODEL_PROVIDER` | `openrouter`, or `fake` (no key needed, chat only). No default. |
| `OPENROUTER_API_KEY` | your OpenRouter key, needed for `openrouter` only. Never commit it. |
| `MODEL` | OpenRouter model id, needed for `openrouter` only |

## Result

Fake provider, two questions in a row (real output of `uv run python -m src.model`):

```
--- sent (1 messages) ---
user: Which skills are more preferred in the AI era?
--- answer ---
fake response

--- sent (3 messages) ---
user: Which skills are more preferred in the AI era?
assistant: fake response
user: Which of those should I learn first?
--- answer ---
fake response
```

The second call sends 3 messages, not 1. The model remembers nothing, so the whole history goes with every question. This is also why long chats cost more, which is the next problem to work on.

Without a usable model the program stops with a message (real output):

```
No model configured: set MODEL_PROVIDER in .env
No model configured: set MODEL and OPENROUTER_API_KEY in .env
No model configured: the agent needs a real model, not 'fake'
```

With `MODEL_PROVIDER=openrouter` the same code gets a real answer from the model in `MODEL`.

## Layout

| Path | Purpose |
| --- | --- |
| `src/config.py` | `Settings`: read and validate `.env` |
| `src/model.py` | `get_model`, `ask` |
| `src/agent.py` | the agent |
| `src/tools.py` | the agent's tools |
| `src/user_context.py` | who is asking, passed to each agent run |
| `app.py` | Streamlit chat page |
| `tests/` | pytest tests |
| `docs/` | architecture and step guides |
| `CLAUDE.md` | working rules for this repo |

## Next

History cost: measure tokens per turn, then decide how to limit them.
