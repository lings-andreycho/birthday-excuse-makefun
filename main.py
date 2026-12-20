"""Funniest excuse for forgetting a birthday.

Writes one line, at most 200 characters, to /output/entry.txt.
The joke: the brain celebrated in a dream and filed the job as done.
"""

import os

LINE = (
    "I remembered your birthday at 3 a.m., bought you a gift in a "
    "dream, and woke up expecting cake my brain had already served."
)


def destination():
    folder = "/output" if os.path.isdir("/output") else "."
    return os.path.join(folder, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, limit is 200")
    if "\n" in LINE:
        raise ValueError("entry must be exactly one line")
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
