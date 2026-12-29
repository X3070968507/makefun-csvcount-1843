#!/usr/bin/env python3
"""Count CSV fields per line by the brief's literal scanner.

Scanner rule: a double-quote toggles the in-quotes flag, except that a
double-quote immediately followed by another double-quote while inside
quotes consumes both as one literal quote and leaves the flag on.  A comma
while the flag is off ends the current field.

For the field *count* this is equivalent to plain quote parity: a doubled
quote inside quotes toggles the flag off and straight back on with no
character in between, so no comma can fall in the gap.  Hence a comma is a
field boundary exactly when an even number of double-quotes precede it on
its line.  Splitting the line at double-quotes and counting commas in the
even-indexed pieces (the pieces outside quotes) therefore gives the same
count as walking the scanner character by character, while letting the
counting run in C-speed bytes operations.  This matters for the large
inputs (up to 12 MB / 500,000 lines).

Only U+002C (comma) and U+0022 (double-quote) mean anything.  Working on
raw bytes is safe for UTF-8 input: neither byte value can occur inside a
multi-byte UTF-8 sequence, and a BOM, NUL, or any other script's commas
and quotation marks are just ordinary bytes here.  Lines end at LF only;
no other separator (VT, FF, U+0085, U+2028, U+2029, ...) ends a line.
"""

import os
import sys

QUOTE = b'"'
COMMA = b","


def count_fields(line: bytes) -> int:
    """Return the number of fields in one line (without its LF)."""
    if QUOTE not in line:
        return line.count(COMMA) + 1
    fields = 1
    # Pieces at even indices lie outside quotes; commas there are field
    # boundaries.  Pieces at odd indices lie inside quotes.
    for piece in line.split(QUOTE)[::2]:
        fields += piece.count(COMMA)
    return fields


def solve(data: bytes) -> bytes:
    """Map the whole input file's bytes to the answer file's bytes."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The trailing LF ends the last line; it does not start a new one.
        # An empty last line is preserved: it shows up as an empty piece
        # before that final empty piece.
        lines.pop()
    # Build the answer incrementally: with up to 500,000 lines this avoids
    # holding a second list of per-line strings beside the split input.
    out = bytearray()
    for line in lines:
        out += str(count_fields(line)).encode("ascii")
        out += b"\n"
    return bytes(out)


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(
        name
        for name in os.listdir(input_dir)
        if not name.startswith(".")
        and os.path.isfile(os.path.join(input_dir, name))
    )
    # The brief puts exactly one <id>.in in the input directory; prefer
    # that suffix so a stray helper file can never be mistaken for it.
    in_names = [name for name in names if name.endswith(".in")] or names
    if not in_names:
        return 1
    in_name = in_names[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(os.path.join(input_dir, in_name), "rb") as handle:
        data = handle.read()

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, stem + ".out")
    with open(out_path, "wb") as handle:
        handle.write(solve(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
