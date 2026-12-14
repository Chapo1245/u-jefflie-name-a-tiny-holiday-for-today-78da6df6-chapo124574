"""Second-Sock Day — a tiny holiday for today.

Writes the one-line entry (129 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Second-Sock Day: wear mismatched socks on purpose and compliment "
    "someone else's — the lost one wasn't lost, it was out exploring."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
