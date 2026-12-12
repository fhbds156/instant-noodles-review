#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

make.fun entry: writes exactly one line, in the voice of a single pack
of instant noodles reviewing the person who keeps boiling it, to
entry.txt in the output directory. No trailing newline, UTF-8, well
inside the competition's 1-199 character gate.
"""

import os

# Drafted against stock gags (broke student, 3am despair) and cut to
# one shelf, one habit, one turn: the third packet this week, stored
# beside the vitamins he never takes, so the noodles — not the
# vitamins — are the part of his routine that actually happens. The
# two-star rating opens it like a Yelp review; the punch lands last.
LINE = (
    "★★☆☆☆ Third packet this week, and he keeps me beside the "
    "vitamins he never takes — at least one of us is part of his routine."
)


def main():
    # Fail loudly instead of writing an entry the gate would reject:
    # entry.txt must be UTF-8 text of 1 to 199 characters, not only
    # whitespace. A bad line here is a bug in this file, so refuse.
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise SystemExit(f"LINE violates the gate: {len(LINE)} characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Never chmod the output directory: in the sandbox it may be owned
    # by another user, and chmod there raises PermissionError and
    # kills the run. Only the file we wrote gets a best-effort chmod.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

    # Read back and verify the bytes on disk are exactly the line, so
    # a truncated or re-encoded write fails here instead of at the gate.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("entry.txt read-back does not match LINE")


if __name__ == "__main__":
    main()
