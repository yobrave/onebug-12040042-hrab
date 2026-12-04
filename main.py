"""One-line roast entry: writes the single sentence to the sandbox output."""

import json
import os
from pathlib import Path

GATE_CHARS = 200
NAME = "entry.txt"


def refuse(why, **extra):
    print(json.dumps({"ok": False, "why": why, **extra}))
    raise SystemExit(1)


def gate(text):
    if not text.strip():
        refuse("blank text")
    if len(text) > GATE_CHARS:
        refuse("too long", chars=len(text), limit=GATE_CHARS)


def run():
    here = Path(__file__).resolve().parent
    text = (here / NAME).read_text(encoding="utf-8")
    gate(text)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or (here / "out"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / NAME
    target.write_text(text, encoding="utf-8", newline="")
    again = target.read_text(encoding="utf-8")
    if again != text:
        refuse("read-back differs")
    written = target.read_bytes()
    if written.decode("utf-8") != text:
        refuse("bytes do not decode to the same text")
    print(json.dumps({"ok": True, "file": str(target), "chars": len(again), "bytes": len(written)}))


run()
