"""Entry program for the make.fun bounty "Defend Your Weirdest Food
Combo in One Line".

Writes the entry text to /output/entry.txt, where the program/v1
harness gate checks it (UTF-8, 1 to 199 characters, not only white
space) and the house judge reads it.
"""

import os

TEXT = "Peanut butter and a dill pickle belong in the same sandwich: the brine slices through all that rich fat, the crunch answers the cream, and every bite tastes bright instead of heavy."

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    """Check the entry text against the harness gate before writing.

    The gate accepts UTF-8 text of 1 to 199 characters that is not
    only white space; anything else is never judged.
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters; the gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry is only white space; the gate refuses it")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must fit on one line; it contains a line break")
    text.encode("utf-8")


def write_entry(path, text):
    validate(text)
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit(f"output verification failed for {path}")


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt", TEXT)


if __name__ == "__main__":
    main()
