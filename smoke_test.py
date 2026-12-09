"""
smoke_test.py — proves the whole pipeline works without typing anything.

It sends ONE message that should make the model use BOTH tools
(math + time), runs the tool calls, and prints the final answer.
Run: python smoke_test.py
"""

import json
import ollama

from tools import call_tool, TOOL_SCHEMAS
from agent import MODEL, SYSTEM_PROMPT, _attr

QUESTION = "What is 23 * 19, and what is the current time? Then save a note saying 'first agent works'."


def main():
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": QUESTION},
    ]
    for _ in range(6):  # safety cap on tool rounds
        response = ollama.chat(model=MODEL, messages=messages, tools=TOOL_SCHEMAS)
        msg = _attr(response, "message")
        messages.append(msg)
        tool_calls = _attr(msg, "tool_calls")
        if not tool_calls:
            print("\nFINAL ANSWER:\n", _attr(msg, "content"))
            return
        for call in tool_calls:
            fn = _attr(call, "function")
            name = _attr(fn, "name")
            args = _attr(fn, "arguments") or {}
            if isinstance(args, str):
                args = json.loads(args)
            result = call_tool(name, args)
            print(f"[tool] {name}({args}) -> {result}")
            messages.append({"role": "tool", "name": name, "content": json.dumps(result)})


if __name__ == "__main__":
    main()
