"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short funny line -- the text an alarm clock sends its
owner at 5 A.M., ending with a period -- to /output/entry.txt.
Deterministic: no clock, no randomness, no input, no network.
"""

import os

ENTRY = (
    "Your consciousness is out for delivery at 5:00, and I told the "
    "courier not to leave it with the bed."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
