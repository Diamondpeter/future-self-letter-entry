#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a single short letter (1-500 chars) to /output/entry.txt.
The letter is about one lesson only: never chase a green candle.
The letter is a fixed constant, so every run writes byte-identical
output. No trailing newline: the file holds exactly the letter text.
Two candidate letters were drafted; this one won because its moment is
concrete (3 a.m., rent money, a 40% climb, a 60% fall) and its rule is
quotable ("if you didn't plan the buy yesterday, you don't buy it
today") — a real letter about a real lesson, not generic advice.
"""

import os

LETTER = (
    "Dear future me \u2014 remember the night you watched that coin climb 40% "
    "while you slept, then bought the top at 3 a.m. with money you needed "
    "for rent? It fell 60% by morning. You weren't investing, you were "
    "chasing a feeling. The chart will always run without you. Let it. "
    "Next time, if you didn't plan the buy yesterday, you don't buy it "
    "today. Love, the you who learned it the expensive way."
)


def main() -> None:
    text = LETTER.strip()
    if not 1 <= len(text) <= 500:
        raise SystemExit(f"letter is {len(text)} chars, outside the 1-500 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
