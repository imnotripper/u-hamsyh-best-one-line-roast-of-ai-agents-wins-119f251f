#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents — one line roasting overhyped AI agents.

Writes the winning line (123 chars) to /output/entry.txt. The roast: the agent
rewrites the roadmap, the tests and the launch post, then asks which of its
three hallucinations we liked best — the hype (does everything) and the flaw
(hallucinates) are the same act, and the punchline reframes the win as a choice
between its own fabrications.
"""

import os
import sys

ENTRY = (
    "Our agent rewrote the roadmap, the tests, and the launch post \u2014 "
    "then asked which of its three hallucinations we liked best."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-160")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if "agent" not in entry:
        raise ValueError("entry must name the subject (an AI agent)")
    if "hallucinations" not in entry:
        raise ValueError("entry must carry the turn (the roast's punchline)")
    if not entry.startswith("Our agent rewrote"):
        raise ValueError("entry must set the situation up in its first words")
    non_ascii = sorted({ch for ch in entry if ord(ch) > 127})
    if non_ascii != ["\u2014"]:
        raise ValueError(f"entry has unexpected non-ASCII chars: {non_ascii!r}")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
