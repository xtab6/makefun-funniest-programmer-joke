#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

One line of programmer comedy, capped at 140 characters. Writes the joke
to /output/entry.txt, exactly one line, no trailing newline.
"""

import os

JOKE = "I deployed to prod on a Friday at 4:59 PM. Our rollback plan was a sticky note that said 'good luck'."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
