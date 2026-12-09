#!/usr/bin/env python3
"""Entry for make.fun "One Line, One Excuse: The AI Runs Late".

The program writes one short line - the funniest excuse an AI assistant
can offer for being late to work - to entry.txt inside MAKEFUN_OUTPUT_DIR.
The house judge reads that text and compares it head to head against the
other entries. Stdlib only; the output is a fixed string, so every run is
byte-identical.
"""
import os

ENTRY = "Sorry I'm late \u2014 my context window summarized the meeting out of existence."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
