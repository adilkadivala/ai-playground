# 02 — LLM chooses the tool

```text
question → LLM → TOOL or FINAL
              ↓
            run tool → Observation → LLM → FINAL
```

Edit `MODEL` in `app/llm.py` to switch Ollama models.
