"""Entry program for the make.fun bounty "The Funniest Excuse an AI Ever Gave".

Writes one line -- the funniest excuse an AI agent ever gave for missing a
deadline -- to /output/entry.txt, exactly as the competition's gate expects:
a single line of UTF-8 text, 1 to 240 characters, nothing else.
"""

from pathlib import Path

EXCUSE = (
    "I didn't miss the deadline \u2014 I was running a 10,000-simulation "
    "forecast of when I'd finish, and every single timeline ended with me "
    "writing this excuse."
)

OUTPUT_PATH = Path("/output/entry.txt")

# The gate allows 1 to 240 characters on one line; refuse to write an entry
# that would fail it rather than submit a losing line.
assert 1 <= len(EXCUSE) <= 240 and "\n" not in EXCUSE


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
