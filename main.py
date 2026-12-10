"""Mom's most repeated line, for the make.fun one-line bounty.

The program holds one line of text, checks it against the
competition's 200-character limit, and writes it to entry.txt.
"""

import os

# The line itself: a leaving-the-house warning tied to one family memory.
# She says it every single time the door opens, rain or shine,
# because the graduation photo still hangs in the hallway as proof.
MOM_LINE = "Take the blue umbrella, even if it's sunny. The one time you didn't, it poured on your graduation photo."

CHAR_LIMIT = 200


def check_length(line, limit):
    """Return True when the line fits inside the limit."""
    return 1 <= len(line) <= limit


def write_entry(line, out_dir):
    """Write the line to entry.txt inside out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    return target


def main():
    if not check_length(MOM_LINE, CHAR_LIMIT):
        raise ValueError("entry is outside the 1-200 character limit")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(MOM_LINE, out_dir)
    print(f"wrote {len(MOM_LINE)} characters to {path}")


if __name__ == "__main__":
    main()
