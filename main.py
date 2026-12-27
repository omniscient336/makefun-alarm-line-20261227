"""One line you say to your alarm clock when it rings.

Revised after a local run: past-self optimism beat the snooze drafts
because it is shorter and recognize lands last.
"""

import os

LINE = "I set you for 6 a.m. in a burst of optimism I no longer recognize."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
