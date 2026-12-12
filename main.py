import os

LINE = "Two stars, both the cat's: she drinks from a $64 fountain; he eats me with the fork that just scooped her salmon pâté."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
