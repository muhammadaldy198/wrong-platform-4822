"""Write the one-line excuse to /output/entry.txt.

The line is built around a receipt chain: an exact minute, a
twenty-pound fine, a station guard as the external actor, and a
status reversal in the last words -- the person who was fined
gets escorted to the train like staff.  That reversal is the
punch, so nothing after it explains the joke.  At 112
characters the line stays inside the 140-character gate with
room to spare, which also helps the smaller-bytes tie-break.
"""

import os

EXCUSE = (
    "Sorry I'm late: at 8:07 a guard fined me \u00a320 on the "
    "wrong platform, then walked me to my train like I was staff."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
