"""Late Again: Funniest One-Line Excuse.

Writes a single one-line excuse for being late to work to
``entry.txt`` inside the output directory.

The grader provides the output directory through the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` in the grading
sandbox); outside the grader it defaults to ``/output`` and falls back
to a local ``out`` directory when ``/output`` is not writable.

The entry is deterministic: every run writes the same line, so both
grading runs produce identical output. Only the Python standard
library is used, and the program reads nothing from the network, the
environment beyond the output directory, or any file outside this
repository.
"""

import os
import sys

# The entry: one line, 85 characters, a deadpan excuse a person could
# actually say to a boss while stretching the truth as far as it will
# go. The premise (a neighbour's knee) is one the rest of the field is
# unlikely to use, and the punchline lands in the words themselves.
ENTRY = "My parcel was left with a neighbour who wanted to tell me about his knee, and he did."


def resolve_output_dir() -> str:
    """Return the directory the entry text must be written to."""
    candidate = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(candidate, exist_ok=True)
        probe = os.path.join(candidate, ".write-test")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return candidate
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main() -> int:
    # Gate check, mirrored locally: 1 to 159 characters, not only
    # whitespace, valid UTF-8.
    if not 1 <= len(ENTRY) <= 159:
        print(f"entry is {len(ENTRY)} characters, must be 1-159", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    ENTRY.encode("utf-8")

    output_dir = resolve_output_dir()
    output_path = os.path.join(output_dir, "entry.txt")
    # Write the file itself; never remove the output directory, which
    # the grader mounts as a volume.
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(f"wrote {output_path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
