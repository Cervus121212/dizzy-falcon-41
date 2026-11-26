"""Meeting-excuse entry generator.

Builds the single-line entry from two literal parts and writes it
byte-exact (no trailing newline) to entry.txt in the output directory.
"""

import os

PART1 = "Sorry, I already watched the recording: "
PART2 = "47 minutes of 'can everyone see my screen?'"


def compose_line():
    """Join the entry parts into the final one-line entry."""
    return PART1 + PART2


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    line = compose_line()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
