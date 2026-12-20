#!/usr/bin/env python3
"""One sentence, chef-briefed: peanut butter for silk,
chilli crisp for fire, lime for brightness. Practical
for a home cook and vivid enough to taste.
"""

import os

LIMIT = 180
LINE = 'Stir in a spoonful of peanut butter, chilli crisp and a squeeze of lime, and the packet broth turns silky, fiery and bright enough to taste like a tiny Bangkok night market.'


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass: checked the cap/output once more; behaviour unchanged.
