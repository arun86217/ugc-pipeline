import cv2
import os

INPUT_VIDEO = "../input_media/input.mp4"
OUTPUT_DIR = "../processed_variations"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def process_variant(name, transform_fn):
    cap = cv2.VideoCapture(INPUT_VIDEO)
    
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    out_path = os.path.join(OUTPUT_DIR, f"{name}.mp4")
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(out_path, fourcc, fps, (width, height))

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = transform_fn(frame)
        out.write(frame)

    cap.release()
    out.release()
    print(f"Saved: {out_path}")
