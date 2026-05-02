import os
from PIL import Image
import cv2

INPUT_DIR = "../input_media"
OUTPUT_DIR = "../processed"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def process_image(path):
    img = Image.open(path)
    img = img.resize((1080, 1080))
    img.save(os.path.join(OUTPUT_DIR, os.path.basename(path)))

def process_video(path):
    cap = cv2.VideoCapture(path)
    out_path = os.path.join(OUTPUT_DIR, os.path.basename(path))

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(out_path, fourcc, 24, (720, 1280))

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.resize(frame, (720, 1280))
        out.write(frame)

    cap.release()
    out.release()

for file in os.listdir(INPUT_DIR):
    path = os.path.join(INPUT_DIR, file)
    
    if file.lower().endswith((".jpg", ".png")):
        process_image(path)
    elif file.lower().endswith(".mp4"):
        process_video(path)
✍️ 2. Caption Generator (Offline, Rule-Based)
