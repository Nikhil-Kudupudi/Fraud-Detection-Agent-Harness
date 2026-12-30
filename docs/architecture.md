# Architecture

Only what is built is drawn here. Each step adds a box.

## Step 00-setup

```mermaid
flowchart LR
    E[".env<br/>provider, key, model id"] --> S["config.py<br/>Settings"]
    S --> C["model.py<br/>ModelClient + chat_history"]
    UI["app.py (Streamlit)<br/>or python -m src.model"] --> C
    C -->|provider = fake| F["fake_model.py<br/>fixed answer"]
    C -->|provider = openrouter| O["OpenRouter<br/>via LangChain"]
    T["tests/ (pytest)"] -.-> S
    T -.-> F
```

Every question sends the full `chat_history` to the model. The model keeps nothing between calls.

## Planned (not built)

The agent will later read the gold tables of Fraud-Detection-System. The steps and design are decided one at a time, after each step is done.
