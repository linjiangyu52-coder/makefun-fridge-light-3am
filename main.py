"""Your Fridge Light Saw Everything at 3 A.M.

A small program that writes one line to /output/entry.txt: the fridge
light's deadpan testimony about a 3 a.m. leftover raid. The line is
built to land all four beats the brief asks for, in order:

1. the leftover, named concretely (the roommate's last garlic wing);
2. the excuse mumbled mid-bite with the door open
   ("just moving it to a smaller box");
3. who gets blamed at breakfast (the roommate himself);
4. a final clause that turns the excuse back on the eater
   (the smaller box was your mouth).
"""

import os
import sys

MAX_CHARS = 160

LINE = (
    "3 a.m. I lit your roommate's last garlic wing as you mumbled "
    "'just moving it to a smaller box,' blaming him at breakfast "
    "— the smaller box was your mouth."
)


def check(line):
    """Fail loudly rather than submit a line the gate would refuse."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    for beat in ("3 a.m.", "garlic wing", "smaller box", "breakfast"):
        if beat not in line:
            raise ValueError(f"missing beat: {beat!r}")
    return line


def write_entry(line, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return path


def main():
    line = check(LINE)
    path = write_entry(line)
    print(line)
    print(f"{len(line)} characters -> {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
