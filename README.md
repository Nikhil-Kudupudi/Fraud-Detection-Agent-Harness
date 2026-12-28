# Fraud-Detection-Agent-Harness

Extension of [Fraud-Detection-System](https://github.com/Nikhil-Kudupudi/Fraud-Detection-System). The goal is an agent that reads its gold tables and answers business questions about fraud. The repo is built step by step, one branch per step.

## Current step: `00-setup`

A chat model you can run, test and talk to, with conversation history. No data and no tools yet.

What exists:
- **Settings:** `src/config.py` reads `.env` once and validates it.
- **Model wrapper:** `src/model.py` has `ModelClient`. It calls OpenRouter (or the fake model) and keeps the chat history.
- **Fake model:** `src/fake_model.py` answers `"fake response"` with no key and no network. It's used in tests.
- **Chat page:** `app.py` is a small Streamlit chat that remembers the conversation.
- **Tests:** `tests/` has 6 pytest tests for settings and the fake model.

Details: [docs/steps/00-setup.md](docs/steps/00-setup.md). Diagram: [docs/architecture.md](docs/architecture.md).

## Run it

Requires Python 3.14 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
cp .env.example .env              # then edit it
uv run python -m src.model        # two questions in the terminal
uv run streamlit run app.py       # chat page in the browser
uv run pytest -q                  # tests, no network
uv run ruff check .               # lint
```

| `.env` key | Meaning |
| --- | --- |
| `MODEL_PROVIDER` | `fake` (default, no key needed) or `openrouter` |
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

With `MODEL_PROVIDER=openrouter` the same code gets a real answer from the model in `MODEL`.

## Layout

| Path | Purpose |
| --- | --- |
| `src/config.py` | `Settings`: read and validate `.env` |
| `src/model.py` | `ModelClient`: ask a question, keep history |
| `src/fake_model.py` | offline model for tests |
| `app.py` | Streamlit chat page |
| `tests/` | pytest tests |
| `docs/` | architecture and step guides |
| `CLAUDE.md` | working rules for this repo |

## Next

History cost: measure tokens per turn, then decide how to limit them.
