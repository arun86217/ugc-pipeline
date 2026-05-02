import cv2
from controlnet_aux import OpenposeDetector
from PIL import Image

INPUT_IMAGE = "../input_media/input.jpg"
OUTPUT_POSE = "../processed/pose.png"

detector = OpenposeDetector.from_pretrained("lllyasviel/ControlNet")

image = Image.open(INPUT_IMAGE).convert("RGB")
pose = detector(image)

pose.save(OUTPUT_POSE)
print("Pose extracted:", OUTPUT_POSE)
🎨 Step 2 — Pose → Image Generation (CPU-friendly)

Use a small Stable Diffusion + ControlNet (works on CPU but slower).
