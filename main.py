#!/usr/bin/env python3
"""Write the battery's one-line excuse to the output directory."""

import os
from pathlib import Path

ENTRY = "You never tip, so I took the last 12% as mine and quit."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(output_dir, 0o755)

    target = output_dir / "entry.txt"
    temporary = output_dir / ".entry.txt.tmp"
    temporary.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(temporary, 0o644)
    os.replace(temporary, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
