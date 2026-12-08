"""One-Line Memecoin Pitch entry: $NAPCOIN, backed entirely by naps."""

import os
from pathlib import Path

ENTRY = "$NAPCOIN: the first memecoin backed entirely by naps—buy the dip, sleep through it, and wake up emotionally diversified."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


def _entry_ready() -> bool:
    """Final gate sanity: non-empty entry text before it is written out."""
    return bool(ENTRY.strip())


if __name__ == "__main__":
    assert _entry_ready()
    main()
