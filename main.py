"""Three-word outage alert plus parenthetical, under 140 characters."""
import os
from pathlib import Path

ENTRY = "Rollback Ate Prod (the backup was decorative)"


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
