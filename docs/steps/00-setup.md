# 00 · Setup: a chat model with history

**Where it fits:** the Interface and Model layers. There is no data, tools or governance yet, on purpose.

## What was built
- `src/config.py`: `Settings`, a frozen dataclass. `from_env()` reads `.env` once. `__post_init__` validates it. The API key is hidden from `repr`.
- `src/model.py`: `ModelClient`. `ask(prompt)` appends your question to `chat_history`, sends the whole list to the model, stores the answer and returns the text. The LangChain model is built on first use with `@cached_property`.
- `src/fake_model.py`: `FakeChatModel`, a LangChain model that returns `"fake response"`.
- `app.py`: a Streamlit chat. The `ModelClient` lives in `st.session_state`, because Streamlit reruns the script on every input.
- `tests/`: pytest tests for settings validation (missing key, missing model, wrong provider, key hidden, fake needs no key) and the fake model.

## Python tools used, and why
| Tool | Where | What it solves |
| --- | --- | --- |
| `@dataclass(frozen=True)` | `Settings` | no hand-written `__init__`; read-only after creation |
| `__post_init__` | `Settings` | validate right after creation |
| `@classmethod` | `Settings.from_env()` | a second way to build the object, without breaking the first |
| `@property` | `masked_key` | a computed value that reads like an attribute |
| `@cached_property` | `ModelClient._llm` | build the model once, only when needed |
| `__repr__` | `ModelClient` | a readable object in logs, without the key |

## Try it
```bash
MODEL_PROVIDER=fake uv run python -m src.model
uv run streamlit run app.py
uv run pytest -q
```
Ask a question, then "Which of those should I learn first?". The follow-up works because the history is sent again.

## Decisions
- **Fake provider is the default.** Tests and a fresh clone run with no key. The risk is forgetting `MODEL_PROVIDER=openrouter` in `.env` and getting `fake response`.
- **OpenRouter only.** One key, many models. Other providers come when needed.
- **No CI yet.** Add it when there are enough tests to protect.
- **History lives in memory.** Refreshing the page clears it.

## What breaks next
- **Cost:** every turn resends everything, so long chats get slower and more expensive.
- **No knowledge:** the model knows nothing about the fraud gold tables.
- **No limits:** anything can be asked, and nothing is logged.
