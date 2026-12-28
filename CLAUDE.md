# CLAUDE.md - working rules for this repo

The owner is a student learning by building. The goal is to understand each step, not to reach the final solution fast.

## Project
Agent that reads the gold tables of Fraud-Detection-System and answers fraud business questions. Planned later, one step at a time: governance, an agent loop, MCP.
Branches follow the build order (`00-setup`, `01-...`). Each branch is one small step.

## How to work
- Go one step at a time. Do only what the current branch needs. Do not build ahead.
- Keep answers short and direct. Show trade-offs before recommending.
- Explain what a new Python feature does and why it's used, in one or two lines. Do not pile on extra topics.
- If something is not needed yet (CI, extra providers, UI, extra patterns), say so and skip it.
- If a step is good enough, say stop. Do not over-engineer.

## Docs
- `README.md` and `docs/architecture.md` describe only what is built today. They grow after each step.
- Never draw or describe planned parts as if they exist. Mark them "planned" in one line at most.
- Each step gets a short `docs/steps/<branch>.md`: what was built, where it fits, how to try it, what breaks next.
- Update the README with real output, copied from a real run. Never invent output.

## Code style
- Every file starts with a docstring header: file name, purpose, contents, how to run or who uses it.
- Every class and public function has a docstring: what it does, args, returns.
- Use Python's built-in tools where they fit:
  - `@dataclass(frozen=True)` for settings and plain data
  - `@property` / `@cached_property` for computed or lazily built values
  - `@classmethod` for alternative constructors, e.g. `from_env()`
  - dunder methods (`__repr__`, `__post_init__`, `__eq__`) instead of hand-written helpers
- Type hints on every function signature.
- Settings are read in one place (`src/config.py`). No other file calls `os.getenv`.
- Secrets never appear in `repr`, logs, prints or commits. `.env` stays git-ignored; `.env.example` shows the keys with fake values.
- Prefer a design pattern only when it solves a real problem in the current step. Name the pattern and the problem in the docstring.

## Tests and tooling
- Python 3.14, packages with `uv`. Import every package you use and declare it in `pyproject.toml`.
- Tests never call the real model (cost, speed, flakiness). Use a fake model.
- The real model call is a manual smoke test: `uv run python -m src.model`.
- Lint with `ruff`, test with `pytest`. CI comes later, once there are enough tests.
- Line endings are LF (`.gitattributes`).

## Git
- One branch per step. Small commits with clear messages.
- Never commit `.env`, keys or `.venv`.
