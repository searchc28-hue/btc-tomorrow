import os

ENTRY = (
    "BTC closes tomorrow at $51,240: the Fed holds with a dovish dot plot, "
    "and negative perp funding forces shorts to cover through the $51,100 "
    "rejection high."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
