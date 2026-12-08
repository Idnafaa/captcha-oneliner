"""Funniest CAPTCHA One-Liner — entry program.

The CAPTCHA speaks: it has been watching the visitor's mouse, and the
visitor was too perfect at being human. One fixed line, written to
OUTPUT_DIR/entry.txt, identical on every run.
"""

import os
import sys

LINE = (
    "Your mouse moved in a perfectly straight line. "
    "Humans wobble. Please wobble more convincingly next time."
)

GATE_MIN = 1
GATE_MAX = 200


def output_dir() -> str:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def build_line() -> str:
    text = " ".join(LINE.split())
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise SystemExit(f"line is {len(text)} chars, gate wants 1..200")
    return text


def main() -> int:
    text = build_line()
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
