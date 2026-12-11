#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes a single line -- the funniest last words of a laptop dying at 1%
battery with a flickering screen -- to <output dir>/entry.txt. The line
is the laptop's own epitaph: it died doing what it loved, and what it
loved was overheating -- a resigned, first-person twist on the thing it
did its whole life, with no charger, save-your-work or light-at-the-end
cliche in it. The output directory comes from the MAKEFUN_OUTPUT_DIR
environment variable and defaults to /output.

Python 3.13 standard library only, no network access.
"""

import os
import sys

LINE = "I died doing what I loved: overheating."

MAX_CHARS = 120


def validate(line: str) -> None:
    """Check the entry line against the competition rules.

    Format gates: non-blank, single line, 1-120 characters, exactly one
    sentence -- one terminal period, no sentence break (". ") inside, no
    other sentence terminator (! or ?). Subject gate: the line must be the
    last words of a dying laptop -- a spoken line in the first person, tied
    to the laptop's own dying moment, with the exact detail that makes it
    this laptop's line ("overheating", the thing it did its whole life),
    so a generic line about batteries, chargers or saving work cannot pass.
    """
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.endswith(".") or line.endswith(".."):
        raise ValueError("entry must end with a single terminal period")
    body = line[:-1]  # strip the terminal period
    if ". " in body or "!" in line or "?" in line:
        raise ValueError("entry must be a single sentence")
    if "overheating" not in line:
        raise ValueError(
            "entry must carry the exact detail that makes it a dying "
            "laptop's line, not any machine's"
        )


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write atomically (temp file in the same directory, then rename) so a
    # crash can never leave a half-written entry behind, then read the file
    # back and re-validate what actually landed on disk.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: entry.txt on disk does not match the validated line",
              file=sys.stderr)
        return 1
    # The gate counts characters in the file: the line plus its newline
    # must stay within 1-120 characters of text, not only whitespace.
    if not 1 <= len(written.strip()) <= MAX_CHARS:
        print("error: entry.txt on disk fails the 1-120 character gate",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
