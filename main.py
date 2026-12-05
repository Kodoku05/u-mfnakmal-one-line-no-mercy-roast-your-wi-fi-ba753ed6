import os
from pathlib import Path


LINE = "My Wi-Fi dropped during my job interview just as they asked about reliability; my router supplied a live reference."

assert 1 <= len(LINE) <= 180
assert "\n" not in LINE and "\r" not in LINE

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
