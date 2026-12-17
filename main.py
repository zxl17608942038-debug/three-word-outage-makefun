"""Entry for make.fun: The Funniest Three-Word Production Outage Alert."""
import os
from pathlib import Path

LINE = 'Rollback Ate Prod (the backup was decorative)'

def write_entry():
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    write_entry()
