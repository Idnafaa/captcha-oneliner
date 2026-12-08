"""Funniest CAPTCHA One-Liner.

A CAPTCHA challenge has been watching the visitor's mouse the whole time,
and the visitor was far too good at moving it. The challenge says so, out
loud, in one line. This program puts that line in entry.txt, the same bytes
on every run.
"""

from pathlib import Path
import os

CAPTCHA_LINE = (
    "Your mouse moved in a perfectly straight line. "
    "Humans wobble. Please wobble more convincingly next time."
)

LOWER, UPPER = 1, 200


def pick_output() -> Path:
    """Where the graded text goes: the harness dir, else /output."""
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.environ.get(key)
        if chosen:
            return Path(chosen) / "entry.txt"
    return Path("/output/entry.txt")


def checked_line() -> str:
    """The single line, squeezed to one line and held to the gate."""
    single = " ".join(CAPTCHA_LINE.split())
    if not LOWER <= len(single) <= UPPER:
        raise ValueError(f"line is {len(single)} chars; gate wants 1..200")
    if not single.strip():
        raise ValueError("line must not be blank")
    return single


def emit() -> None:
    destination = pick_output()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(checked_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
