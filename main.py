#!/usr/bin/env python3
"""Make the AI judge feel thankful — make.fun bounty entry (v2).

Writes one short text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a short text written to thank the AI judge reading it.

Python 3.13, standard library only, no network, deterministic.
"""

import os

TEXT = """The snow is still falling when your neighbor takes his shovel out and clears the path to your gate. You never see him do it. You wake to dark stones, wet and bare, and the shovel leaning against the fence.

His own path lies under the snow when he goes back inside. A single line of footprints. The lamp burning in his window.

The path was clear before you thought to ask."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
