# Fraud-Detection-Agent-Harness

Extension of [Fraud-Detection-System](https://github.com/Nikhil-Kudupudi/Fraud-Detection-System). The goal is an agent that reads its gold tables and answers business questions about fraud. The repo is built step by step, one branch per step.

## Current step: `00-setup`

Project setup and a first model call. Nothing else yet.

What was done:
- Created the project with `uv` (Python 3.14).
- Added the packages: `langchain`, `langchain-openrouter`, `python-dotenv`.
- Added `.env` for the API key and model name (git-ignored). `.env.example` shows the format.
- Added `src/model.py`: loads `.env`, calls the model through OpenRouter, prints the answer.

## Run it

```bash
uv sync
cp .env.example .env    # for a real model: MODEL_PROVIDER=openrouter, plus your key and model id
uv run python -m src.model
```

| `.env` key | Meaning |
| --- | --- |
| `MODEL_PROVIDER` | `fake` (default, no network) or `openrouter` |
| `OPENROUTER_API_KEY` | your OpenRouter key (never commit) |
| `MODEL` | OpenRouter model id |

## Result

Prompt: `Which skills are more preferred in the AI era?`

Model: `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`. The call succeeded. The start of the answer:

> ## Skills that Are Most Valued in the AI Era
> The rapid adoption of artificial-intelligence (AI) technologies is reshaping the labor market. While many routine tasks are being automated, the demand for **human-centric, high-order capabilities** is rising...

## Layout

| Path | Purpose |
| --- | --- |
| `src/model.py` | model call check |
| `app.py` | browser page: chat that keeps the history for the browser session |
| `docs/architecture.md` | design, updated each step |
| `pyproject.toml`, `uv.lock` | dependencies |

## Next

Package and env checks that fail with a clear message. The architecture and this README grow only as each step is built.
