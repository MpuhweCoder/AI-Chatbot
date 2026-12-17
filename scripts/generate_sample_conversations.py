"""Run scripted conversations and save them as docs/SAMPLE_CONVERSATIONS.md."""


import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from chatbot import ChatBot  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = {
    "Order tracking (multi-turn context)": ["hi", "where is my order", "it's 48213", "thanks"],
    "Returns and shipping": ["what's your return policy?", "and how long does delivery take?", "bye"],
    "Fallback handling": ["what is the capital of France?", "can i pay with paypal"],
}

out = ["# Sample Conversations", "", "_Generated with `python scripts/generate_sample_conversations.py`._", ""]
for title, turns in SCRIPTS.items():
    bot = ChatBot(persist_logs=False, seed=7)
    out += [f"## {title}", "", "```text"]
    for turn in turns:
        reply = bot.respond(turn)
        out.append(f"You : {turn}")
        out.append(f"Aria: {reply.text}   [intent={reply.intent}, confidence={reply.confidence:.2f}]")
    out += ["```", ""]
(ROOT / "docs" / "SAMPLE_CONVERSATIONS.md").write_text("\n".join(out), encoding="utf-8")
print("Wrote docs/SAMPLE_CONVERSATIONS.md")
