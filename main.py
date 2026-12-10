import os

ENTRY = "Shipped: the fix. Doing: apologizing to the 4,000 users it emailed twice. Blocked: Dave, who must approve the apology for the thing he told me to send."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
