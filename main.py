#!/usr/bin/env python3
"""Hot Take — make.fun entry: writes the one-liner to /output/entry.txt.
The line is a single sentence; the script only writes it out, nothing more."""
from pathlib import Path

LINE = "The best AI coding agent is the one that admits it guessed — the rest just ship their hallucinations with confidence and a green test suite."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
