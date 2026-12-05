#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry writer.

Writes exactly one original four-line game pitch to /output/entry.txt
(or $MAKEFUN_OUTPUT when set). Python 3.13 standard library only,
deterministic, no network, no reads outside this repository.
"""

import os
import sys

ENTRY = (
    "Name: The Afterlife Florist\n"
    "Hook: You arrange bouquets for ghosts, and every flower means something different each night, so one wrong stem can insult the dead.\n"
    "Core loop: A ghost drifts in with a half-remembered epitaph; you read their regrets, snip three stems from your midnight garden, and hand over the bouquet before their candle burns out.\n"
    "Why replay: Each night reshuffles the flower-language dictionary, deals a new garden and new ghosts with new regrets, and your regulars remember every bouquet you ever gave them, so no two nights - and no apology - ever repeats.\n"
)


def main() -> int:
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
