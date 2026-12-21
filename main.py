# SPDX-License-Identifier: MIT
import os, sys
from pathlib import Path
ENTRY = "Sorry I'm late — the reindeer unionized at midnight and demanded dental, and frankly, Blitzen's teeth were a safety issue."
def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
if __name__ == "__main__":
    main()
