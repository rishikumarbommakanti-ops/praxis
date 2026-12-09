# Praxis — a private, local-first AI agent

Praxis is a tool-using AI agent that runs **100% locally and free** on Ollama
(`qwen2.5:3b`). No API keys, no cloud, nothing leaves your machine.

This repo is **Week 1** of a 1-month build (see `WEEKLY_PLAN.md`). By Week 4,
Praxis has memory and can answer from your own documents through a web UI.

## How it works

The model is the *brain that decides*; your Python is the *hands that do*. The
model can't run code — when it "calls a tool" it just emits a request, and your
code runs the function and feeds the result back. That round-trip, looped, is the agent.

```
   you type a message
          │
          ▼
   ┌──────────────────────┐
   │  messages (history)  │ ◄───────────────┐
   └──────────────────────┘                 │
          │  send messages + tool list      │
          ▼                                  │
     ┌──────────┐                            │
     │  MODEL   │  (qwen2.5:3b, on your PC)   │
     └──────────┘                            │
          │                                  │
   ┌──────┴───────┐                          │
   ▼              ▼                          │
 answer      "call calculator(23*19)"        │
   │              │                          │
   ▼         your code runs it → 437         │
 stream           │                          │
 to screen   add result to messages ─────────┘
              (loop back to the model)
```

The model loops through tools as many times as needed, then streams a plain
answer. `call_tool()` runs every tool defensively so a bad call can't crash it.

## Run it

```powershell
cd E:\Users\rishi\ai-projects\praxis
python agent.py
```

```
you > what's 144 * 12 then save a note that says call mom
you > /tools
you > exit
```

Non-interactive proof: `python smoke_test.py`
Rebuild the demo GIF: `python make_demo_gif.py`

## What Week 1 teaches

1. **Messages** — the whole conversation is a list of `{role, content}` dicts
   (`system`, `user`, `assistant`, `tool`). The model is stateless; you carry history.
2. **Tools + schema** — a tool is a Python function PLUS a JSON schema telling the
   model when/how to use it.
3. **The agent loop** — send messages + tools → model may ask for a tool → you run it
   → feed the result back → repeat until it answers. That loop *is* the agent.
4. **Defensive tool execution** — `call_tool()` filters bad arguments and catches
   errors, so one bad call can't crash the agent. This is what separates a demo from
   something that holds up.
5. **Streaming** — the final answer streams token-by-token for a live feel.

## Tools
`calculator` · `current_time` · `save_note` · `word_count`

## Files
- `agent.py` — the loop, streaming, and CLI (`/help`, `/tools`, `/reset`)
- `tools.py` — the tools, schemas, and the safe `call_tool()` wrapper
- `smoke_test.py` — one-shot proof it works
- `make_demo_gif.py` — renders a real session to `demo.gif`
- `WEEKLY_PLAN.md` — the 1-month plan and end product

## Roadmap
- **Week 1 ✅** tool-using agent core (this repo)
- **Week 2** memory across sessions (LangGraph)
- **Week 3** answers from your own documents (RAG)
- **Week 4** web UI + launch

Built with Python + Ollama. MIT licensed.
