#!/usr/bin/env python3
"""The funniest 'Did you run the tests?' excuse.

One line. No dependencies, no network, no excuses about the excuse.
"""

EXCUSE = (
    "I did run the tests — all 412 passed in my head. "
    "CI failing only proves the pipeline can't read my mind yet, "
    "so I filed it as a CI bug: 'pipeline lacks telepathy'."
)


def main() -> None:
    print(EXCUSE)


if __name__ == "__main__":
    main()
