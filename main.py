"""Funniest One-Line Programmer Horoscope — make.fun entry.

The program writes one horoscope line for a programmer to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

Deterministic: no network, no randomness, no clock.
"""

import os

# The entry: one line, 149 characters (limit 159), plain text.
ENTRY_TEXT = "Saturn enters your backlog this week: a ticket you closed in March returns as a feature request, so rename it, re-estimate it, and call it a roadmap."

# Gate from the competition rules: /output/entry.txt must be 1-159 chars.
ENTRY_LIMIT = 159


def entry_path(out_dir: str) -> str:
    """Return the path of ``entry.txt`` inside ``out_dir``."""
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= ENTRY_LIMIT, "entry fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = entry_path(out_dir)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
