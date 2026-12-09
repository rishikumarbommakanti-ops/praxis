"""
agent.py — Praxis, a local-first tool-using AI agent.

Runs 100% on your machine via Ollama. No API keys, no cloud.

THE AGENT LOOP (this is the whole idea):
  1. Keep the conversation as a list of messages.
  2. Send it to the model WITH the list of tools it may use.
  3. The model either answers, or asks to call a tool.
  4. If it asks, we RUN the tool and add the result to the conversation.
  5. Loop so the model can use that result.
  6. When it answers with no tool call, we STREAM the answer to the screen.

Upgrades in this version: live token streaming, /help /tools /reset commands,
and graceful exit.
"""

import json
import ollama

from tools import call_tool, TOOLS, TOOL_SCHEMAS

AGENT_NAME = "Praxis"
MODEL = "qwen2.5:3b"  # local; swap to qwen2.5:1.5b for speed

SYSTEM_PROMPT = (
    f"You are {AGENT_NAME}, a concise, friendly local AI assistant. "
    "When a tool gives a more accurate answer (math, the time, saving or "
    "measuring text), call it instead of guessing. After using tools, reply "
    "in one short, natural sentence."
)

HELP = "commands:  /help   /tools   /reset   exit"


def _attr(obj, key, default=None):
    """Read a field whether the ollama response is a dict or a typed object."""
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


def _tool_call_to_dict(tc):
    """Normalise a streamed tool-call into plain dicts for history + execution."""
    fn = _attr(tc, "function")
    args = _attr(fn, "arguments") or {}
    if isinstance(args, str):
        try:
            args = json.loads(args)
        except Exception:
            args = {}
    return {"name": _attr(fn, "name"), "arguments": args}


def answer_turn(messages):
    """Handle one user turn: use tools until ready, then stream the answer."""
    while True:
        content = ""
        tool_calls = []
        prefixed = False

        # stream the model's response; tool calls arrive as part of the stream
        for chunk in ollama.chat(
            model=MODEL, messages=messages, tools=TOOL_SCHEMAS, stream=True
        ):
            msg = _attr(chunk, "message")
            if msg is None:
                continue
            for tc in _attr(msg, "tool_calls") or []:
                tool_calls.append(_tool_call_to_dict(tc))
            piece = _attr(msg, "content") or ""
            if piece:
                if not prefixed:
                    print(f"{AGENT_NAME.lower()} > ", end="", flush=True)
                    prefixed = True
                print(piece, end="", flush=True)
                content += piece

        if tool_calls:
            # record the model's request, then run each tool and feed results back
            messages.append({
                "role": "assistant",
                "content": content,
                "tool_calls": [{"function": tc} for tc in tool_calls],
            })
            for tc in tool_calls:
                name, args = tc["name"], tc["arguments"]
                print(f"   .. {name}({args})")
                result = call_tool(name, args)
                messages.append({"role": "tool", "name": name,
                                 "content": json.dumps(result)})
            continue  # loop so the model can read the tool results

        print("\n")
        messages.append({"role": "assistant", "content": content})
        return


def run():
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    print(f"{AGENT_NAME} is awake — local & offline. "
          f"Type a message ('/help' for commands, 'exit' to quit).\n")
    while True:
        try:
            user = input("you > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nbye!")
            return
        if not user:
            continue
        low = user.lower()
        if low in {"exit", "quit"}:
            print("bye!")
            return
        if low == "/help":
            print(HELP, "\n")
            continue
        if low == "/tools":
            print("tools:", ", ".join(TOOLS), "\n")
            continue
        if low == "/reset":
            messages = [{"role": "system", "content": SYSTEM_PROMPT}]
            print("(context cleared)\n")
            continue

        messages.append({"role": "user", "content": user})
        answer_turn(messages)


if __name__ == "__main__":
    run()
