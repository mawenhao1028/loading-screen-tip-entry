#!/usr/bin/env python3
"""Write one loading-screen tip about surviving everyday adult life."""

from pathlib import Path

TIP = (
    "Tip: Laundry isn't a chore you finish \u2014 it's a subscription "
    "that auto-renews the moment you sit down."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TIP + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
