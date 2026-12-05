import os

# Satu baris komentar untuk entry yang ringkas.

# One line, written exactly as judged.

LINE = "It deleted my unsent apology, restored the ad I closed, and proudly reclaimed 0.0004 GB."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
