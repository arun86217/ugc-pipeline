import os

# Get absolute base directory (project root)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

folders = [
    os.path.join(BASE_DIR, "input_media"),
    os.path.join(BASE_DIR, "processed"),
    os.path.join(BASE_DIR, "processed_variations"),
    os.path.join(BASE_DIR, "captions"),
    os.path.join(BASE_DIR, "metadata"),
    os.path.join(BASE_DIR, "models"),
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)
    print(f"Ensured: {folder}")

print("Project folders created (cross-platform safe).")
