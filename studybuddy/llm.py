

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

def get_llm():
    load_dotenv()

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        llm = ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=1
        )

    elif provider == "ollama":
        llm = ChatOllama(
            model="llama3.2",
            temperature=1
        )

    else:
        raise ValueError(f"Unsupported LLM_PROVIDER: {provider}")

    return llm
