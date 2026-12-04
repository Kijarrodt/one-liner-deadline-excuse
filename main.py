"""A small script that stores a one-line excuse for a missed deadline.

It keeps a single sentence that reframes blowing a deadline as serious
research: a long-running experiment in how patient a deadline can be
before it starts complaining. The script writes that sentence out to a
text file for whatever consumes the entry. If the results ever do arrive,
they will presumably also be late.
"""

import os

LINE = "I didn't miss the deadline — I was conducting a longitudinal study on how long a deadline can be ignored before it files a complaint, and the results are due any day now."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    """Save the one-liner to the output file."""
    if not 1 <= len(LINE) <= 280:
        raise ValueError("LINE must be between 1 and 280 characters long")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
