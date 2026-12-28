"""
sample file to check model invocation using openrouter api key and model name from .env file
"""
import os
import pathlib

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage

ROOT_PATH = pathlib.Path(__file__).resolve().parents[1]
load_dotenv(ROOT_PATH / ".env")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("MODEL")

def call_model() -> AIMessage:
    model = init_chat_model(model=MODEL, model_provider="openrouter", api_key=OPENROUTER_API_KEY)
    response = model.invoke(
        "Which skills are more preferred in the AI era?"
    )
    return response


if __name__ == "__main__":
    response = call_model()
    print(response)