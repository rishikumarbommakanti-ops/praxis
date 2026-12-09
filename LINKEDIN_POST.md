# LinkedIn post — Praxis, Week 1 launch

**Attach:** demo.gif

---

4 tools. 1 model. 0 cloud. My laptop just ran its own AI agent. 🤖

I'm starting a 1-month build-in-public challenge: a private, local-first AI agent that runs entirely on my own machine — no API keys, no cloud, nothing leaving the laptop.

Week 1 is live. Meet Praxis.

It doesn't just chat — it decides when to reach for a tool:
🧮 calculator for math
🕐 clock for the time
📝 note-taker to remember things
🔤 word counter

The lesson that stuck wasn't the happy path. The model handed one of my tools a bad argument and crashed it — so I built a defensive layer that filters every tool call and never lets one bad call take down the agent. That's the line between a demo and something that holds up.

The month ahead:
Week 1 ✅ the agent core — tools + streaming  ← you're here
Week 2 → memory across sessions
Week 3 → answers from my own documents (RAG)
Week 4 → a web UI + launch

End goal: my own private, offline AI agent — with tools, memory and my own files.

Built with Python + Ollama (Qwen2.5), running fully on my machine.

AI engineers, SOC folks — what would you want a local agent like this to do next? 👇

Code in the comments.

#AIEngineering #AgenticAI #LLM #Python #BuildInPublic
