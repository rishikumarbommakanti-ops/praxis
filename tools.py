"""
tools.py — the things Praxis is allowed to DO.

Core idea of an "agent": the model doesn't just talk. It looks at your
message, decides a tool would help, and asks to call it. Each tool is:
  1. a normal Python function (the actual action), and
  2. a JSON schema that tells the model when/how to use it.
Good schemas = a smarter agent.
"""

import datetime
import inspect
import pathlib

NOTES_FILE = pathlib.Path(__file__).parent / "notes.txt"


# ---------- the actual tool functions ----------

def calculator(expression: str) -> dict:
    """Evaluate a basic arithmetic expression like '23 * 19 + 4'."""
    allowed = set("0123456789+-*/(). ")
    if not set(expression) <= allowed:
        return {"error": "Only numbers and + - * / ( ) are allowed."}
    try:
        return {"result": eval(expression, {"__builtins__": {}})}
    except Exception as e:
        return {"error": str(e)}


def current_time() -> dict:
    """Return the current local date and time."""
    return {"now": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}


def save_note(text: str) -> dict:
    """Append a timestamped note to notes.txt."""
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{stamp}] {text.strip()}\n")
    # return only the file name, never the full local path
    return {"saved": text.strip(), "at": stamp, "file": NOTES_FILE.name}


def word_count(text: str) -> dict:
    """Count the words and characters in a piece of text."""
    return {"words": len(text.split()), "characters": len(text)}


# name -> function
TOOLS = {
    "calculator": calculator,
    "current_time": current_time,
    "save_note": save_note,
    "word_count": word_count,
}


def call_tool(name: str, args: dict) -> dict:
    """Run a tool SAFELY. Small models sometimes invent a tool name or pass
    extra/garbage arguments, so we reject unknown tools, keep only the
    arguments the function accepts, and never let a tool crash the agent."""
    fn = TOOLS.get(name)
    if fn is None:
        return {"error": f"unknown tool '{name}'"}
    accepted = inspect.signature(fn).parameters
    clean = {k: v for k, v in (args or {}).items() if k in accepted}
    try:
        return fn(**clean)
    except Exception as e:
        return {"error": str(e)}


# ---------- how the model SEES the tools ----------

TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluate a basic arithmetic expression. Use for any math.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string", "description": "e.g. '23 * 19 + 4'"}
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "current_time",
            "description": "Get the current local date and time.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "save_note",
            "description": "Save a short note to a file for the user.",
            "parameters": {
                "type": "object",
                "properties": {"text": {"type": "string", "description": "The note to save"}},
                "required": ["text"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "word_count",
            "description": "Count the number of words and characters in some text.",
            "parameters": {
                "type": "object",
                "properties": {"text": {"type": "string", "description": "The text to measure"}},
                "required": ["text"],
            },
        },
    },
]
