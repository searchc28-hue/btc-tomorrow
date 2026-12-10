"""BTC Tomorrow entry: one-line price call.

Writes the call to /output/entry.txt. The bounty caps the output at
160 characters on a single line, so build_entry() asserts both the
length and the single-line shape before anything is written.
"""

import os

MAX_CHARS = 160  # bounty one-line limit
OUTPUT_PATH = "/output/entry.txt"

CALL = (
    "BTC closes tomorrow at $51,240: a dovish Fed hold plus deeply negative "
    "perp funding forces short-covering through the $51,100 rejection high."
)

def build_entry() -> str:
    """Return the final one-line call exactly as submitted."""
    assert len(CALL) <= MAX_CHARS, f"call is {len(CALL)} chars, limit {MAX_CHARS}"
    assert "\n" not in CALL, "call must stay on one line"
    return CALL


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    write_entry()
