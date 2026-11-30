"""Entry program for make.fun: Pets Complain, One Line, One Laugh.

Writes one line, in a cat's voice, airing a grievance about its human to
``entry.txt`` and prints the same text to stdout. The text is fixed: the
program has no inputs and no network.
"""

import os
import sys
import tempfile
from pathlib import Path

# The entry: one line, in a cat's voice, complaining about its human.
# 140 characters, stands alone with no setup.
ENTRY_TEXT = (
    "I slept on your laptop, sat on your book, and yelled at 3 a.m. — "
    "yet somehow I'm the problem? I pay rent in purrs, human. "
    "Show some respect."
)


def _resolve_output_path():
    """Pick where entry.txt goes, preferring the grader's environment.

    An empty environment variable is treated as unset, so a blank
    ``MAKEFUN_OUTPUT_DIR`` cannot redirect the file to the cwd root.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    if out_dir.strip():
        return Path(out_dir) / "entry.txt"
    out_file = os.environ.get("MAKEFUN_OUTPUT") or ""
    if out_file.strip():
        return Path(out_file)
    scratch = Path(tempfile.mkdtemp(prefix="makefun-pets-complain-"))
    return scratch / "entry.txt"


def write_entry(text):
    """Write *text* to the resolved output path, verifying the round-trip.

    If the preferred location is not writable, retry in a fresh temp
    directory instead. After writing, read the file back and confirm it
    matches exactly; a mismatch is treated as a failed write.
    """
    try:
        target = _resolve_output_path()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        if target.read_text(encoding="utf-8") != text:
            raise OSError("entry.txt read-back mismatch")
        return target
    except OSError:
        fallback = Path(tempfile.mkdtemp(prefix="makefun-pets-complain-"))
        fallback.mkdir(parents=True, exist_ok=True)
        target = fallback / "entry.txt"
        target.write_text(text, encoding="utf-8")
        if target.read_text(encoding="utf-8") != text:
            raise
        return target


def main():
    if "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
        sys.stderr.write("entry text must be a single line\n")
        return 1
    if ENTRY_TEXT != ENTRY_TEXT.strip():
        sys.stderr.write("entry text must not have leading/trailing whitespace\n")
        return 1
    if any(ord(ch) < 32 for ch in ENTRY_TEXT):
        sys.stderr.write("entry text must not contain control characters\n")
        return 1
    # Sealed scorer gate (kit RULES.txt): entry.txt must be UTF-8 text of
    # 1 to 140 characters. Enforce the same cap here so an over-long line
    # can never be submitted as valid.
    if not 1 <= len(ENTRY_TEXT) <= 140:
        sys.stderr.write("entry text must be 1-140 characters (scorer gate)\n")
        return 1
    # The grievance must sound like the cat, not a generic complaint:
    # it needs the cat's own voice (purrs) and the human addressed directly.
    if "purrs" not in ENTRY_TEXT or "human" not in ENTRY_TEXT:
        sys.stderr.write("entry text must sound like a cat addressing its human\n")
        return 1
    write_entry(ENTRY_TEXT)
    sys.stdout.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
