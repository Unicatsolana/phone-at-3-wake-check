"""Write the one-line entry for the phone-at-3% comedy contest.

The joke is mechanical, not decorative: every wake-up to check the
battery spends the battery being checked, so the check itself is
what drops the phone from 3% to 2%. One sentence, well under the
140-character gate, in the phone's own panicked voice.
"""

import os

LINE = "I'm at 3% — stop waking me to check, that's how I become 2%."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
