"""Write a deterministic Bitcoin market call for make.fun."""

import os
from pathlib import Path


# BTC fell from $52,221 to $43,714 in about a day on an AI/quantum
# encryption panic plus a liquidation cascade. Forced selling into thin bids
# points to one more leg down before any reclaim of $46,000.
# Gate: the entry is valid only at 1-160 characters.
CALL = "BTC breaks $42,000 within 48h as the quantum-panic liquidation cascade keeps forced-selling into thin bids; reclaiming $46,000 invalidates it."


def validate_call(text):
    if not text:
        raise SystemExit("CALL must not be empty.")
    if len(text.splitlines()) != 1 or "\n" in text or "\r" in text:
        raise SystemExit("CALL must be a single line.")
    if len(text) > 160:
        raise SystemExit("CALL must not exceed 160 characters.")
    return text


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    validate_call(CALL)
    (output_dir / "entry.txt").write_text(CALL, encoding="utf-8")
    print(CALL)
    print(f"Character count: {len(CALL)}")


if __name__ == "__main__":
    main()
