import re

from llm import chat
from tools import TOOLS

PROMPT = """You use tools. Reply with exactly one line:
TOOL: <name> | <arg>
FINAL: <answer>

Tools:
- calculator | math like 17*24
- get_time | (leave arg empty)
- get_weather | location to get weather
- echo | text to repeat

After a tool Observation, reply FINAL.
"""


def run_agent(question: str, max_steps: int = 4) -> str:
    messages = [
        {"role": "system", "content": PROMPT},
        {"role": "user", "content": question},
    ]

    for _ in range(max_steps):
        reply = chat(messages)
        print(reply)
        messages.append({"role": "assistant", "content": reply})

        if reply.upper().startswith("FINAL:"):
            return reply.split(":", 1)[1].strip()

        m = re.match(r"TOOL:\s*(\w+)\s*\|\s*(.*)", reply, re.I)
        if not m:
            return reply

        name, arg = m.group(1).lower(), m.group(2).strip()
        result = TOOLS[name](arg) if name in TOOLS else f"Error: unknown tool {name}"
        print(f"→ {result}")
        messages.append({"role": "user", "content": f"Observation: {result}\nReply FINAL:"})

    return "Stopped: max steps reached."
