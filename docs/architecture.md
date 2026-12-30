# Architecture

Only what is built is drawn here. Each step adds a box.

## Step 01 (so far)

```mermaid
flowchart LR
    E[".env<br/>provider, key, model id"] --> S["config.py<br/>Settings"]
    S --> C["model.py<br/>get_model + ask"]
    UI["app.py (Streamlit)<br/>or python -m src.model"] --> C
    A["agent.py<br/>refuses fake"] --> C
    A --> TL["tools.py<br/>search placeholder"]
    U["user_context.py"] --> A
    C -->|provider = fake| F["LangChain fake model<br/>fixed answer"]
    C -->|provider = openrouter| O["OpenRouter<br/>via LangChain"]
    T["tests/ (pytest)"] -.-> S
    T -.-> C
    T -.-> A
```

Every chat question sends the full history to the model. The model keeps nothing between calls.

## Planned (not built)

The agent will later read the gold tables of Fraud-Detection-System. The steps and design are decided one at a time, after each step is done.
