"""
make_demo_gif.py — run Praxis for real, then render the session as a
terminal-style animated GIF (demo.gif) for sharing.

The transcript is REAL output from the agent, just drawn as an animation.
Temperature is pinned to 0 so every tool reliably fires.
Run: python make_demo_gif.py
"""

import json
import textwrap
from pathlib import Path

import ollama
from PIL import Image, ImageDraw, ImageFont

from tools import call_tool, TOOL_SCHEMAS
from agent import MODEL, SYSTEM_PROMPT, AGENT_NAME, _attr

HERE = Path(__file__).parent
OUT = HERE / "demo.gif"

PROMPTS = [
    "Use your calculator to compute 144 * 12.",
    "Count the words in: agentic ai is the future",
    "Save a note that says: finished week 1 of my AI agent build.",
]

W, H = 1000, 600
BG = (13, 17, 23)
BAR = (22, 27, 34)
COL = {
    "banner": (63, 185, 80),
    "user": (88, 166, 255),
    "tool": (139, 148, 158),
    "assistant": (201, 209, 217),
}
WRAP = 74


def font(bold=False, size=21):
    name = "consolab.ttf" if bold else "consola.ttf"
    try:
        return ImageFont.truetype(f"C:/Windows/Fonts/{name}", size)
    except OSError:
        return ImageFont.load_default()


def run_capture():
    name = AGENT_NAME.lower()
    lines = [("banner", "$ python agent.py"),
             ("banner", f"{AGENT_NAME}  -  local tool-using AI agent  -  qwen2.5:3b on Ollama")]
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for prompt in PROMPTS:
        lines.append(("user", f"you > {prompt}"))
        messages.append({"role": "user", "content": prompt})
        for _ in range(6):
            resp = ollama.chat(model=MODEL, messages=messages, tools=TOOL_SCHEMAS,
                               options={"temperature": 0})
            msg = _attr(resp, "message")
            messages.append(msg)
            tcs = _attr(msg, "tool_calls")
            if not tcs:
                lines.append(("assistant", f"{name} > {(_attr(msg, 'content') or '').strip()}"))
                break
            for call in tcs:
                fn = _attr(call, "function")
                tname = _attr(fn, "name")
                args = _attr(fn, "arguments") or {}
                if isinstance(args, str):
                    args = json.loads(args)
                lines.append(("tool", f"   .. tool: {tname}({args})"))
                messages.append({"role": "tool", "name": tname,
                                 "content": json.dumps(call_tool(tname, args))})
    return lines


def wrap_lines(lines):
    out = []
    for style, text in lines:
        for chunk in textwrap.wrap(text, WRAP) or [""]:
            out.append((style, chunk))
    return out


def draw(visible):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 38], fill=BAR)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([18 + i * 26, 13, 32 + i * 26, 27], fill=c)
    d.text((W // 2 - 95, 10), f"{AGENT_NAME.lower()} — week 1",
           font=font(False, 18), fill=(139, 148, 158))
    y = 56
    f, fb = font(False), font(True)
    for style, text in visible[-16:]:
        use = fb if style in ("banner", "user") else f
        d.text((24, y), text, font=use, fill=COL[style])
        y += 32
    return img


def main():
    print("running agent for real (temperature 0)...")
    lines = wrap_lines(run_capture())
    frames, durations, shown = [], [], []
    for style, text in lines:
        if style == "assistant":
            step = max(1, len(text) // 18)
            for i in range(0, len(text) + 1, step):
                frames.append(draw(shown + [(style, text[:i])]))
                durations.append(45)
            shown.append((style, text))
            frames.append(draw(shown)); durations.append(700)
        else:
            shown.append((style, text))
            frames.append(draw(shown))
            durations.append(500 if style == "user" else 350)
    frames.append(draw(shown)); durations.append(2200)
    frames[0].save(OUT, save_all=True, append_images=frames[1:],
                   duration=durations, loop=0, optimize=True)
    print(f"saved {OUT}  ({len(frames)} frames, {OUT.stat().st_size/1024:.0f} KB)")


if __name__ == "__main__":
    main()
