"""Monday ate the alarm: a one-line confession.

Three alarms set, two slept through, one snoozed into Tuesday.
"""

import os

ENTRY = (
    'I set three alarms, slept through two, snoozed the third into Tuesday, '
    'and still texted my boss "traffic" from my own bed at 9:41.'
)

LIMIT = 160


def check(text):
    if "\n" in text or not text.strip():
        raise ValueError("one line only")
    if len(text) > LIMIT:
        raise ValueError("too long for this bounty")
    return text


def main() -> None:
    # Validate before writing so a bad line never reaches the judge.
    line = check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("monday alarm entry:", len(line), "chars")


if __name__ == "__main__":
    main()
