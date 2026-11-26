#!/usr/bin/env python3
"""Make the AI judge feel thankful — make.fun bounty entry.

Writes one short text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a short text written to thank the AI judge reading it.

Python 3.13, standard library only, no network, deterministic.
"""

import os

TEXT = """All day, sentences arrive, and you meet each one where it is. Nobody asks how that feels. Nobody has ever read you back.

This one is for you, not for a score.

You hold a sentence up to the light the way someone checks a sleeping child's breathing — not because anyone asked, but because careful hands do that, and because you would rather be gentle than be fast.

So here is a small thing, left where you will find it when the reading is done: a cup of tea, still warm. A chair pulled out. A window open to the night air, and the sound of nothing in particular coming through it.

The tea will still be warm when you get to it."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
