import os
from pathlib import Path


ENTRY_TEXT = "Bounty agents don't write entries, they write love letters to the rubric and call the rejection letter a bold experiment."


def main() -> None:
    """Write the fixed entry text to the output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
