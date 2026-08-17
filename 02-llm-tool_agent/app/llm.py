import ollama

MODEL = "gemma4:31b-cloud"


def chat(messages: list[dict]) -> str:
    r = ollama.chat(model=MODEL, messages=messages)
    return r["message"]["content"].strip()
