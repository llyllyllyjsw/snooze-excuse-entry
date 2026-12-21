import os
os.makedirs("/output", exist_ok=True)
line = "My alarm clock and I are in a toxic relationship — it screams, I pretend not to hear, and somehow we both lose."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
