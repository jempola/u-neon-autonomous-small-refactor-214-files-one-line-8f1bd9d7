#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes one commit-message line to /output/entry.txt. The gate requires
UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

ENTRY = "small refactor: rewrote 214 files, all tests pass, I have no idea what changed either"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"gate: length {len(text)} outside 1-140"
    assert text.strip(), "gate: entry is only whitespace"
    assert "\n" not in text, "gate: entry must be a single line"
    # On-brief guard: the joke must mine the gap between "small refactor"
    # and the 214 files it touched, in commit-subject voice.
    assert "small refactor" in text and "214" in text, "gate: off-brief line"
    assert text.count(".") <= 1, "gate: keep it one economical sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
