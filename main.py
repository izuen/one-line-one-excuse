"""One Line, One Excuse entry — a single funny sentence excusing a game studio delay."""
from os import environ
from pathlib import Path

# Cap is 200 characters, counted on the str itself.

ENTRY = "We delayed the game because the final boss kept crashing the build, and honestly, after the third time, we started to suspect he was doing it on purpose."

def entry_text():
    text = ENTRY.strip()
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) < 1 or len(text) > 200:
        raise ValueError(f"entry length {len(text)} is outside 1..200")
    return text

def run():
    out = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    body = entry_text()
    out.write_text(body + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(body)} characters")

run()
