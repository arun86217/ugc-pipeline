import cv2
import os

INPUT_VIDEO = "../input_media/input.mp4"
OUTPUT_DIR = "../processed_variations"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def process(name, transform):
    cap = cv2.VideoCapture(INPUT_VIDEO)

    fps = cap.get(cv2.CAP_PROP_FPS)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    out = cv2.VideoWriter(
        os.path.join(OUTPUT_DIR, f"{name}.mp4"),
        cv2.VideoWriter_fourcc(*'mp4v'),
        fps,
        (w, h)
    )

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = transform(frame)
        if len(frame.shape) == 2:  # grayscale fix
            frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)

        out.write(frame)

    cap.release()
    out.release()
    print(f"{name} done")

process("flip", lambda f: cv2.flip(f, 1))
process("bright", lambda f: cv2.convertScaleAbs(f, alpha=1.2, beta=30))
process("gray", lambda f: cv2.cvtColor(f, cv2.COLOR_BGR2GRAY))

[STEP_DONE: 3]

[DONE]
