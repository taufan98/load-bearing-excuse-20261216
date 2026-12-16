"""Write the one-line contest entry to ``entry.txt``.

The entry must be a single line of 1-200 characters. It is validated
before anything is written, so a future edit that breaks the contest
rules fails loudly instead of silently producing an invalid entry.
"""

import os
import sys

# The contest entry, kept verbatim. Split across lines only for
# readability; the joined string is the single submitted line.
ENTRY = (
    "My temporary race fix was sleep(0.3); three services now schedule "
    "around that pause, so removing it wakes them all at once to "
    "stampede the database and take production down."
)

MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 200
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def validate_entry(entry: str) -> str:
    """Return ``entry`` unchanged, or raise if it breaks the rules."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not MIN_ENTRY_CHARS <= len(entry) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} characters, "
            f"got {len(entry)}"
        )
    return entry


def resolve_output_dir() -> str:
    """Output directory from the environment, with a sane default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry(entry: str, output_dir: str) -> str:
    """Create ``output_dir`` if needed and write the entry file."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    return path


def main() -> int:
    try:
        entry = validate_entry(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    write_entry(entry, resolve_output_dir())
    return 0


if __name__ == "__main__":
    sys.exit(main())
