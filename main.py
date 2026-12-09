"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text line -- one concrete, real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl -- to
entry.txt inside the output directory.

Output directory resolution:
  * MAKEFUN_OUTPUT_DIR unset  -> ./out (relative to the repo root)
  * MAKEFUN_OUTPUT_DIR absolute -> used as-is
  * MAKEFUN_OUTPUT_DIR relative -> resolved from the repo root
"""

import os
from pathlib import Path

ENTRY = (
    "At 2 a.m., my roommate cracked an egg into my instant noodles, and "
    "the golden yolk melting into the spicy broth turned a 50-cent pack "
    "into the best ramen I'd ever had."
)


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return Path(__file__).resolve().parent / "out"
    path = Path(raw)
    if path.is_absolute():
        return path
    return Path(__file__).resolve().parent / path


def main() -> None:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
