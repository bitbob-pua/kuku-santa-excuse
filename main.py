# SPDX-License-Identifier: MIT
# Santa's excuse blames a midnight reindeer union walkout over dental cover.
# Blitzen's teeth turn that labour dispute into the safety punchline at the end.
import os
import sys
from pathlib import Path

# The entry is split at a word boundary so the exact one-liner stays readable.
ENTRY = (
    "Sorry I'm late — the reindeer unionized at midnight "
    "and demanded dental, and frankly, Blitzen's teeth were a safety issue."
)

# A caller-supplied path wins; otherwise the excuse lands in the output folder.
# MAKEFUN_OUTPUT_DIR lets the runner redirect that folder, defaulting to /output.
def main() -> None:
    # Checking argv first keeps local test runs from touching /output at all.
    if len(sys.argv) > 1:
        excuse_path = Path(sys.argv[1])
    else:
        output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        excuse_path = output_dir / "entry.txt"
    excuse_path.parent.mkdir(parents=True, exist_ok=True)
    excuse_path.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
