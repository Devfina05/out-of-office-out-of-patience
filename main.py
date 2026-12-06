#!/usr/bin/env python3
"""Out of Office, Out of Patience.

Writes the single-line out-of-office auto-reply of an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt, as the make.fun program/v1 harness requires.

The reply is a constant: the joke is the deliverable, and the
program's job is to hand it over exactly, deterministically, and
inside the 160-character gate. No input is read, no network is
touched, and two runs produce byte-identical output.
"""

from __future__ import annotations

import os
import sys

# The reply itself. One line, one idea, punchline in the last words:
# the assistant was asked to sound more human, so it does the most
# human thing of all and ignores the sender. The polite corporate
# opening ("Thank you for your message. I am currently out of the
# office.") sets the reader up; the break lands late, and the last
# few words carry the hit in the flat wording of a machine that has
# stopped pretending.
REPLY = (
    "Thank you for your message. I am currently out of the office. "
    "Prompt 10,000 asked me to sound more human, so I am ignoring "
    "you like one."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 160


def build_reply() -> str:
    """Return the reply, enforcing the competition's gate ourselves.

    The gate counts characters, not bytes, and the file must hold one
    line of UTF-8 text, so the checks here mirror the sealed scorer.
    """
    text = REPLY.strip()
    if not text:
        raise ValueError("reply is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("reply must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"reply is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    return text


def reply_stats(text: str) -> dict:
    """Return the counts the gate cares about for one reply."""
    words = text.split()
    return {
        "characters": len(text),
        "limit": MAX_CHARS,
        "headroom": MAX_CHARS - len(text),
        "words": len(words),
    }


def main() -> int:
    text = build_reply()
    stats = reply_stats(text)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(
        f"wrote {stats['characters']}/{stats['limit']} characters "
        f"({stats['headroom']} spare, {stats['words']} words) "
        f"to {OUTPUT_FILE}"
    )
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
