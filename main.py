#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 — entry for
make.fun bounty u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.

Writes one bold, specific prediction line (1-200 chars) about how
crypto and AI compound in 2027 to /output/entry.txt, with a local
fallback to output/entry.txt.
"""

import os

ENTRY = (
    "By December 2027, AI agents will execute over half of all spot "
    "crypto trades, autonomous wallets paying each other in stablecoins "
    "for compute, data and block space."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the competition gate: UTF-8 text, 1-200 chars,
    not only whitespace, and exactly one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    validate(ENTRY)
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip mismatch"


if __name__ == "__main__":
    main()
