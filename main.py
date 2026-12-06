"""One-Sentence Moon Restaurant Review.

Writes a single sentence reviewing the Moon as a restaurant, as if
the writer has just eaten there: the chef serves one grey rock, the
waiter has not spoken since 1969, the bill charges by the kilo of
air — and yet the diner tipped, because from the only table the
whole Earth hangs over dinner like a chandelier.

Python 3 standard library only. Deterministic: the same bytes on
every run.
"""

LINE = (
    "The chef serves one grey rock, the waiter has not spoken since "
    "1969, and the bill charges by the kilo of air \u2014 yet I "
    "tipped, because from the only table, the whole Earth hangs over "
    "dinner like a chandelier."
)


import hashlib
import os
import sys


def resolve_output_path():
    """Output dir from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 240:
        print(f"error: line is {len(LINE)} characters, must be 1-240",
              file=sys.stderr)
        sys.exit(1)
    if LINE != LINE.strip() or "\n" in LINE:
        print("error: line must be a single non-blank line",
              file=sys.stderr)
        sys.exit(1)

    # The entry must be exactly one sentence: a single terminal
    # period, and nothing after it.
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("error: line must be one sentence ending in exactly one period",
              file=sys.stderr)
        sys.exit(1)

    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Confirmation: read the file back and verify it holds exactly the
    # line we meant to write, then report its sha256 so any later run
    # can be checked byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != (LINE + "\n").encode("utf-8"):
        print("error: entry.txt does not match the intended line",
              file=sys.stderr)
        sys.exit(1)

    # Explicit digest check: the sha256 of the expected bytes must
    # equal the sha256 of the bytes read back from disk.
    expected_bytes = (LINE + "\n").encode("utf-8")
    expected_digest = hashlib.sha256(expected_bytes).hexdigest()
    actual_digest = hashlib.sha256(written).hexdigest()
    if expected_digest != actual_digest:
        print("error: sha256 mismatch: expected "
              f"{expected_digest}, got {actual_digest}",
              file=sys.stderr)
        sys.exit(1)
    digest = actual_digest
    print(f"wrote {len(LINE)} characters to {path}")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
