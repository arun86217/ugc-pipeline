import cv2
import numpy as np
import os

INPUT_IMAGE = "../input_media/input.jpg"
POSE_IMAGE = "../processed/pose.png"
OUTPUT_PATH = "../processed/warp_fast.png"

if not os.path.exists(INPUT_IMAGE) or not os.path.exists(POSE_IMAGE):
    raise FileNotFoundError("Missing input or pose image")

img = cv2.imread(INPUT_IMAGE)
pose = cv2.imread(POSE_IMAGE)

h, w = img.shape[:2]
pose = cv2.resize(pose, (w, h))

# Simple blending (fast warp approximation)
alpha = 0.6
blended = cv2.addWeighted(img, alpha, pose, 1 - alpha, 0)

cv2.imwrite(OUTPUT_PATH, blended)
print("Warp fast output saved:", OUTPUT_PATH)
