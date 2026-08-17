# 02 — LLM Tool Agent

Ollama decides → tool runs → answer.

```bash
source .venv/bin/activate
pip install -r requirements.txt
python -m app.main "What is 17 * 24?"
python -m app.main "What time is it?"
```

Change the model in `app/llm.py` (`MODEL = "..."`).
