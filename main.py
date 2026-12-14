"""Overslept excuse: the alarm clock that quit on the job.

The joke runs on a workplace-retirement mechanism. Instead
of malfunctioning or being snoozed, the clock formally
retires at 6:59, a single minute before its one duty, and
leaves behind an encouraging farewell note: "You've got
this." That unearned confidence is the setup. The reply
"I did not." is the whole punchline, kept flat and last so
nothing after it can soften the admission. A precise time,
a quoted note, and a three-word denial carry the entire
oversleep story inside ninety characters, with no filler.
"""

import os
from pathlib import Path

# Length gate from the brief: at least one character, never
# more than one hundred and twenty. Named here so the check
# below reads as policy rather than as magic numbers.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 120

# The closing denial the whole mechanism points at. Pinning
# it as a constant lets the gate verify the punch survives
# any future edit to the line above it.
PUNCHLINE = "I did not."

# Ninety characters exactly. The retirement time (6:59)
# lands early for concreteness, the quoted note supplies
# the false confidence in the middle, and the denial
# closes the line without explaining anything further.
ENTRY_TEXT = (
    "Sorry, my alarm clock retired at 6:59 and left a note "
    "saying 'You've got this.' I did not."
)

# Where the grader looks unless a test redirects output.
DEFAULT_OUTPUT_DIR = Path("/output")
OUTPUT_FILENAME = "entry.txt"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"


def output_path() -> Path:
    """Return the file the entry should be written to.

    Normally that is entry.txt inside /output, which is
    where the grader reads it. When MAKEFUN_OUTPUT_DIR is
    set, its directory replaces /output instead, so local
    tests run this identical path into a scratch folder
    rather than touching the real output location.
    """
    override = os.environ.get(OUTPUT_DIR_ENV, "").strip()
    base_dir = Path(override) if override else DEFAULT_OUTPUT_DIR
    return base_dir / OUTPUT_FILENAME


def _reject(reason: str) -> None:
    """Raise one consistent, self-explaining gate error."""
    raise ValueError(f"invalid entry: {reason}")


def check_gate(text: str) -> None:
    """Verify the line still satisfies every brief rule.

    The rules, in order: length between the named minimum
    and maximum, some non-space content, a single line,
    no padding at either edge, no doubled spaces, no tab
    characters, and the punchline preserved at the end.
    Each failure names the broken rule and, where useful,
    the offending value, so a bad edit is obvious at once
    instead of surfacing as a silent judging loss.
    """
    length = len(text)
    if length < MIN_ENTRY_CHARS or length > MAX_ENTRY_CHARS:
        _reject(
            f"length {length} outside "
            f"{MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} chars"
        )
    if not text.strip():
        _reject("text is only white space")
    if "\n" in text or "\r" in text:
        _reject("text spans more than one line")
    if text != text.strip():
        _reject("leading or trailing space wastes characters")
    if "  " in text:
        _reject("double space dulls the reading rhythm")
    if "\t" in text:
        _reject("tab would render as uneven spacing")
    if not text.endswith(PUNCHLINE):
        _reject(f"must end with the punchline {PUNCHLINE!r}")


def write_entry() -> Path:
    """Validate, write the entry, and return its path.

    Validation runs before any directory is created, so a
    rejected line never leaves a partial file behind. The
    parent directory is created on demand because a fresh
    grading container may not provide /output in advance.
    Returning the path makes the result easy to log or
    assert in a test without recomputing it.
    """
    check_gate(ENTRY_TEXT)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY_TEXT, encoding="utf-8")
    return destination


if __name__ == "__main__":
    write_entry()
