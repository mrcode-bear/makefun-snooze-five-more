#!/usr/bin/env python3
"""Write one snooze excuse to /output/entry.txt.

The joke is a shift already worked: dreaming of being at work all night
counts as overtime, so five more minutes is a refusal to do it unpaid.
Every word is load-bearing — the plea, the dream-shift, the punchline.
Revision pass: kept the entry line unchanged, checked the plea still
opens the line, the dream-shift still sets up the overtime refusal,
and the punchline still lands last with nothing explaining the joke.
Second look: the sleep setting stays implied by the plea itself,
so no extra scene-setting is needed before the overtime refusal.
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
