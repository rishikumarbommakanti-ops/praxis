# Praxis — a 1-Month Build

**End product (Week 4):** *Praxis* — a private, local-first AI agent that runs
100% on your own machine (no API keys, no cloud) and can:
- hold a conversation and **use tools**,
- **remember you** across sessions,
- **answer from your own documents** (RAG),
- run in your **browser** with a simple UI.

In one line: *your own private ChatGPT — with tools, memory and your files — fully offline.*

Built in public, shipped weekly. Learn by building; every week ends with something real.

---

### Week 1 — The core: a tool-using agent ✅ (shipped)
- **Learn:** messages & roles, tool/function calling, the agent loop, defensive tool execution, streaming.
- **Build:** local CLI agent on Ollama (`qwen2.5:3b`) with 4 tools + live streaming + commands.
- **Ship:** this repo + Week 1 launch post.

### Week 2 — Memory: it remembers you
- **Learn:** persistent state, conversation memory, and why frameworks exist.
- **Build:** memory that survives restarts; begin moving the loop into **LangGraph**.
- **Ship:** "my agent now remembers me" update.

### Week 3 — Knowledge: it reads your documents (RAG)
- **Learn:** embeddings, chunking, vector search, retrieval.
- **Build:** ask questions and get answers grounded in YOUR files, locally.
- **Ship:** "I gave my agent a memory of my notes" update.

### Week 4 — Face + launch: a web app
- **Learn:** Streamlit/FastAPI, streaming UI, packaging, telling the story.
- **Build:** a clean browser UI over the agent; polish and document end-to-end.
- **Ship:** launch post + demo video + pin the repo.

---

**Rules that make this work**
- Ship ugly, then improve. A working half-thing beats a perfect plan.
- Every week ends public — that's reputation compounding.
- Local/free (Ollama) until a paid API is truly needed.
- One project that grows beats six half-projects. Depth > scatter.
