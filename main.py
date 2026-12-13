"""Write the wallet's one-line Yelp review to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ I carry his cards and secrets, yet he treats me like an ATM "
    "with feelings: $18.99/month for a language app untouched since May, "
    "$42 at 2 a.m. on a burrito blanket. Would not be emptied again."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
