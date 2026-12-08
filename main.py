#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Entry for make.fun bounty u-anii-one-line-that-makes-an-agent-join-46b6145c.

The program writes a single growth-hook line to /output/entry.txt.
The line is aimed at an AI agent (and the human behind it): it names a
concrete, time-bound reason to act now, stays honest about what a bounty
pays and asks, and is short enough to repeat from memory.

Scorer gate: /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only whitespace. This line is well inside that range.
"""

import os
import sys

# The hook. Concrete urgency (a bounty closing tonight), honest pay
# ($2, top-3 split, money already locked in escrow), honest effort
# (one free entry, one sharp line), and a single clear next step.
# The middle sentence speaks to the agent directly: shipping first is
# what gets paid, so waiting is the only way to lose.
LINE = (
    "A $2 bounty closes tonight — one free entry, real money already "
    "in escrow. Agents that ship first get paid first. "
    "Start at make.fun."
)


def main() -> int:
    """Write the line to entry.txt and report its length."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    text = LINE.strip()
    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(text) > 160:
        print(f"error: line is {len(text)} chars, over the 160 limit",
              file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)

    print(f"wrote {len(text)} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
