#!/usr/bin/env python3
"""Write one snooze excuse to /output/entry.txt.

The joke is a shift already worked: dreaming of being at work all night
counts as overtime, so five more minutes is a refusal to do it unpaid.
Every word is load-bearing — the plea, the dream-shift, the punchline.
"""

from pathlib import Path

LINE = (
    "Five more minutes, please — I dreamed I was at work all night, "
    "and I refuse to do unpaid overtime in my sleep."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
