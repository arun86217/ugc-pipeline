import cv2
import os

INPUT_VIDEO = "../input_media/input.mp4"
OUTPUT_DIR = "../processed_variations"

os.makedirs(OUTPUT_DIR, exist_ok=True)

cap = cv2.VideoCapture(INPUT_VIDEO)

fps = cap.get(cv2.CAP_PROP_FPS)
fourcc = cv2.VideoWriter_fourcc(*'mp4v')

out = cv2.VideoWriter(
    os.path.join(OUTPUT_DIR, "resized_720p.mp4"),
    fourcc,
    fps,
    (720, 1280)
)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (720, 1280))
    out.write(frame)

cap.release()
out.release()

print("Transformed video saved.")

[STEP_DONE: 2]
