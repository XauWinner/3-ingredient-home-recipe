"""Entry: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (at most 160 characters) to /output/entry.txt:
a 3-ingredient recipe whose trick is a technique, not a 4th ingredient.
"""

import os

LINE = (
    "4 skin-on chicken thighs, 50g salted butter, 1 lemon: cold pan, medium, "
    "skin-down untouched 12 min; flip 5, butter and juice in"
    "\u2014glass-crisp skin, glossy sauce."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Reject anything the sealed gate would reject."""
    if not line or not line.strip():
        raise ValueError("entry line is empty or whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} gate")
    return line


def write_entry(line, path=OUTPUT_PATH):
    """Write the line with no trailing newline; fall back beside this file
    only if /output cannot be created or written (local VM check)."""
    validate(line)
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(line)
        return path
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8", newline="") as fh:
            fh.write(line)
        return fallback


def main():
    write_entry(LINE)


if __name__ == "__main__":
    main()
