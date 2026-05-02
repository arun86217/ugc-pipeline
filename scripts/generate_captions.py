import random
import json
import os

TEMPLATES = [
    "Feeling naughty today 😈",
    "You won’t believe what happens next…",
    "Only for my VIPs 💋",
    "Late night vibes… you in?",
    "This one’s special 🔥"
]

INPUT_DIR = "../processed"
OUTPUT_FILE = "../captions/captions.json"

files = os.listdir(INPUT_DIR)

if not files:
    print("No processed media found.")
    exit()

captions = {file: random.choice(TEMPLATES) for file in files}

with open(OUTPUT_FILE, "w") as f:
    json.dump(captions, f, indent=2)

print("Captions generated.")
