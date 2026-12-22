"""Write the cat's one-line excuse for the judge to read.

One line of 115 characters, under the 280-character limit,
written to /output/entry.txt exactly as approved.
"""

import os

LINE = "I didn't knock it over. I conducted a surprise gravity audit, and frankly, your shelf failed in front of witnesses."


def main() -> None:
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "one line only"
    assert 1 <= len(LINE) <= 280, "line must fit the 280-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
