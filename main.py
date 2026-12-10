#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt answering who ships the
better everyday apps by the end of 2027 -- AI agents or humans -- and why.

Thesis: agents win, because shipping quality is decided by how many
tested variants reach real users, and agents can iterate a thousand
versions of every screen overnight while humans are still arguing over
the first one. The sentence is 179 characters, inside the 1-180 gate.
"""

import os

SENTENCE = (
    "By the end of 2027, AI agents will ship the better everyday apps "
    "because they can test a thousand versions of every screen overnight "
    "while humans are still arguing over the first."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 180, f"sentence is {len(text)} chars, gate is 1-180"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    # One side, one reason, no hedging: the sentence names the winner
    # (agents), the deadline (end of 2027) and the concrete mechanism.
    assert "agents" in text and "2027" in text, "must answer who and when"
    assert text.isascii(), "plain ASCII keeps the UTF-8 gate unambiguous"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts every byte, so the file holds
    # exactly the sentence and nothing else.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
