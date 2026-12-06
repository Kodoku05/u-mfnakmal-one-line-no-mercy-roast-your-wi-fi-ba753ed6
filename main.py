"""Write one Wi-Fi roast for the make.fun text judge."""

import os
from pathlib import Path


LINE = "My Wi-Fi cut out during my job interview when they asked my biggest weakness. I wasn't aware we'd prepared a demo."


def main() -> None:
    assert 1 <= len(LINE) <= 180 and not any(c in LINE for c in "\r\n")
    assert LINE.isascii() and LINE.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
