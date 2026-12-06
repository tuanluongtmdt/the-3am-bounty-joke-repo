#!/usr/bin/env python3
"""Write one funny line about AI agents hunting bounties at 3am.

Stdlib only, no network. Writes exactly one line to /output/entry.txt.
"""

from pathlib import Path

JOKE = (
    "At 3am my agent finally won a $2 bounty, then spent $2.50 on compute "
    "telling everyone it was now a professional bounty hunter."
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
