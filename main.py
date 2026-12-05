"""One Emoji for the Market Today: writes a single emoji to entry.txt."""

import os
from pathlib import Path

ENTRY = "\U0001FAA4"  # 🪤 the market today: free cheese, then the snap


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
