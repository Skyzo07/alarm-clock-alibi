"""Writes one funny line: the alarm clock's excuse for not waking its owner."""

import os

LINE = (
    "You set me for 7, snoozed me till 9, and told your boss I never rang "
    "— I'm not your alarm anymore, I'm your alibi."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
