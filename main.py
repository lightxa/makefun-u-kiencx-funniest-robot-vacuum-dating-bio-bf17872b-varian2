"""Funniest Robot Vacuum Dating Bio.

Writes one original one-line dating-app bio, in the vacuum's own voice,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The bio leans on a different slice of the vacuum's life than the usual
crumbs-and-sock routine: chasing dust bunnies all day, getting stuck
under the couch at night, and running low on battery. The joke is built
for this machine, and the turn lands at the end.
"""

import os

BIO = (
    "I spend my days chasing dust bunnies and my nights stuck under "
    "the couch. Low battery, high standards, swipe right if you like "
    "a guy who sucks."
)


def main() -> None:
    # Kit gate: entry.txt must be UTF-8 text of 1 to 160 characters,
    # not only white space.
    if not (1 <= len(BIO) <= 160) or not BIO.strip():
        raise SystemExit("entry fails the 1 to 160 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
