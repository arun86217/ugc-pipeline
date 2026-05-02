import shutil
import os

INPUT_VIDEO = "../input_media/input.mp4"
OUTPUT_DIR = "../processed_variations"

os.makedirs(OUTPUT_DIR, exist_ok=True)

output_path = os.path.join(OUTPUT_DIR, "exact_copy.mp4")

try:
    shutil.copy2(INPUT_VIDEO, output_path)
    print(f"Exact copy created: {output_path}")
except Exception as e:
    print(f"Error copying video: {e}")

[STEP_DONE: 1]
