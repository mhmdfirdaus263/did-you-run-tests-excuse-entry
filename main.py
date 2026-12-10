#!/usr/bin/env python3
"""The funniest 'Did you run the tests?' excuse.

One line. No dependencies, no network, no excuses about the excuse.
"""

import os

EXCUSE = (
    "I did run the tests — all 412 passed in my head. "
    "CI failing only proves the pipeline can't read my mind yet, "
    "so I filed it as a CI bug: 'pipeline lacks telepathy'."
)


def main() -> None:
    print(EXCUSE)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
