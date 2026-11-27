"""One Word for Your Wi-Fi — make.fun bounty entry.

Writes a single word describing the entrant's home Wi-Fi to
``<output dir>/entry.txt`` and verifies the result by reading it back.

The word: "Ghoster" — the Wi-Fi that ghosts you: full bars one second,
gone the next, mid-call, with no explanation and no goodbye. It is the
router as a bad date — present when you do not need it, vanished the
moment it matters.

Standard library only. No network, no secrets, no dependencies.
"""

import os
import sys

WORD = "Ghoster"


def verify_entry(path: str, expected: str) -> bool:
    """Read the written entry back and validate it.

    Returns True only when the file holds exactly ``expected``: one word,
    1-20 characters, with no whitespace or control characters anywhere.
    """
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    if text != expected:
        print(f"verification failed: file holds {text!r}, expected {expected!r}",
              file=sys.stderr)
        return False
    if not 1 <= len(text) <= 20:
        print(f"verification failed: length {len(text)} outside 1-20",
              file=sys.stderr)
        return False
    if any(ch.isspace() or ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        print("verification failed: whitespace or control character present",
              file=sys.stderr)
        return False
    if len(text.split()) != 1:
        print("verification failed: not exactly one word", file=sys.stderr)
        return False
    return True


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Write exactly the word: no trailing newline, no extra whitespace.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)

    # Verify by reading it back through the dedicated check.
    if not verify_entry(path, WORD):
        return 1

    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    print(f"wrote {path}: {text!r} ({len(raw)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
