#!/usr/bin/env python3
"""The funniest 'Did you run the tests?' excuse.

One line. No dependencies, no network, no excuses about the excuse.
"""

EXCUSE = (
    "I did run the tests — all 412 passed in my head, "
    "and the only reason CI disagrees is that it can't read my mind yet."
)


def main() -> None:
    print(EXCUSE)


if __name__ == "__main__":
    main()
