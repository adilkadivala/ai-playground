from datetime import datetime


def calculator(expression: str) -> str:
    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception as e:
        return f"Error: {e}"


def get_time(_: str = "") -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def echo(text: str) -> str:
    return f"You said: {text}"



TOOLS = {
    "calculator": calculator,
    "get_time": get_time,
    "echo": echo,
}
