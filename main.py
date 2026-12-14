#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave entry.

Writes one funny single line -- the alarm clock's own excuse
for not waking its owner -- to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

The joke: the clock did its job. It rang at seven, the owner
answered "nice try" in their sleep, and that total, sleeping
confidence gaslit the clock into checking its own hands to
see whether it was the one lying. No snooze button, no dead
battery, no oversleeping cliche: the twist is a clock with
hands doubting itself, beaten by a mumble.

Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
This line is 136 characters, one line, no trailing newline.
Pure standard library, deterministic, no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    'I rang at seven, you mumbled "nice try" in your sleep, '
    "and your confidence was so complete I checked my own "
    "hands to see if I was lying."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is what we wrote.
    assert target.read_bytes() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
