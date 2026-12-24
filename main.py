#!/usr/bin/env python3
"""Write one original one-line joke spoken by a phone at 3% battery.

Theme research (three angles considered):
1. Bureaucratic phone: it spends its last power asking permission to save
   itself instead of just enabling Low Power Mode. (chosen)
2. Smug phone: it dims itself, kills apps, and keeps enough charge to
   vibrate when the owner finds the wrong cable.
3. Blame-shifting phone: a farewell that blames the long video started at 4%.

Angle 1 wins because the Low Power Mode prompt is a specific, instantly
recognised phone behaviour, and the twist -- asking instead of acting while
dying -- lands on the first read without a cliche farewell.
"""

import os

LINE = (
    "I'm at 3%, yet I'm spending my last power politely asking about "
    "Low Power Mode instead of just turning it on myself."
)

# Gate guard: the sealed scorer only accepts 1-140 characters.
assert 1 <= len(LINE) <= 140, len(LINE)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
