#!/usr/bin/env python3
"""Write one loading-screen tip about surviving everyday adult life."""

from pathlib import Path

TIP = (
    "Tip: You don't finish laundry \u2014 you renew your subscription to it "
    "every time you sit down for five minutes."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TIP + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
