#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entrypoint (Python 3, stdlib only).

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader's
container). No trailing newline: the file holds the joke and nothing else.

The joke: our stand-up's "Quick Updates" slide has outlasted two interns
and one marriage — a slide meant to be quick that has quietly become the
longest-running fixture in the office, outliving the people and the
relationship that passed through it.
"""

import os

JOKE = "Our stand-up has a slide called 'Quick Updates' that has outlasted two interns and one marriage."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Gate self-check: 1-199 UTF-8 chars, not only whitespace, one sentence.
    text = JOKE
    if not (1 <= len(text) <= 199):
        raise SystemExit(f"entry is {len(text)} characters (gate: 1-199)")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    # Round-trip check: the file on disk must be the joke, byte for byte.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        if fh.read() != text:
            raise SystemExit("entry.txt differs from the joke after writing")
    print(f"entry.txt written to {out_path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
