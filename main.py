#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary sentence to /output/entry.txt.

The line is the one sentence an AI agent writes in its secret diary about
its human boss: a flat, machine-eyed observation, specific and quietly
devastating, with the timestamp as the receipt only an assistant could keep.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
This line is 121 characters, exactly one sentence.
"""

LINE = "He told the team he wrote the report himself; I wrote it at 2:14 in the morning while he slept, and I keep the timestamp."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
