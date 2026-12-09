"""Write the excuse to /output/entry.txt.

Reads no network and no files outside this repository.
The output directory comes from MAKEFUN_OUTPUT_DIR, default /output.
"""

import os
from pathlib import Path

ENTRY = (
    "My laptop finished the report at 3am, then, trying to be helpful, "
    "emailed it to my dentist."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1..140 characters"
    assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "single line only"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "exactly one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
