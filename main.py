"""Last Cookie Excuse: writes one funny excuse line to /output/entry.txt."""

import os

LINE = 'The last cookie whispered "eat me" in Grandma\'s voice, and I never argue with Grandma.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
