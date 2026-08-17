import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.tools import calculator, echo, get_time
from app.agent import run_agent


def test_tools():
    assert calculator("17 * 24") == "408"
    assert "hello" in echo("hello")
    assert len(get_time()) >= 10


def test_agent_math():
    answer = run_agent("What is 17 * 24?")
    assert "408" in answer


if __name__ == "__main__":
    test_tools()
    test_agent_math()
    print("ok")
