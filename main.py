import os

TEXT = "The best AI coding agent is the one that admits it guessed — the rest just ship their hallucinations with confidence and a green test suite."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
