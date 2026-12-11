"""Emit one short letter for a friend after a first crypto mistake."""

import os

LETTER = """Hey — tell me the real number. Not rounded down. All of it.
I hid my first loss, $63, for nine days. At family dinner I smiled at the table, then checked the chart in the bathroom, heart hammering over the sink. Alone, $63 felt like proof I was stupid — and stupid people bet bigger to erase shame.
What saved me was one line in a notebook: 'The chat was already in, so I clicked. I wasn't buying; I was joining.' A mistake written down stays a mistake. A secret one starts giving orders.
Write yours, eat, sleep. Tomorrow we look together, in daylight. You told me the truth; that is exactly the friend I trust."""


def main() -> None:
    # One plain UTF-8 text file is the whole entry.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LETTER + "\n")
    print(LETTER)
    print(len(LETTER), "characters")


if __name__ == "__main__":
    main()
