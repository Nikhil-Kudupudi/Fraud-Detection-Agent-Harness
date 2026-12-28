# Architecture

Only what is built is drawn here. Each step adds a box.

## Step 00-setup

```mermaid
flowchart LR
    E[".env<br/>API key + model id"] --> M["src/model.py<br/>call_model()"]
    M --> O["OpenRouter<br/>via LangChain"]
    O --> R["Answer printed"]
```

## Planned (not built)

The agent will later read the gold tables of Fraud-Detection-System. The steps and design are decided one at a time, after each step is done.
