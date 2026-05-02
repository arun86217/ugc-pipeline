import tkinter as tk
from tkinter import filedialog
import os
import subprocess
import threading

ROOT = "../"

def select_image():
    file_path = filedialog.askopenfilename(filetypes=[("Images", "*.jpg *.png")])
    if not file_path:
        return

    os.makedirs(INPUT_DIR, exist_ok=True)
    target = os.path.join(INPUT_DIR, "input.jpg")

    with open(file_path, "rb") as src, open(target, "wb") as dst:
        dst.write(src.read())

    result_label.config(text="Processing...")
    threading.Thread(target=run_pipeline).start()

def run_pipeline():
    steps = [
        "pose_warp_fast.py",
        "pose_to_image_onnx_fast.py",
        "upscale.py"
    ]

    for step in steps:
        result = subprocess.run(["python", os.path.join(SCRIPTS_DIR, step)])
        if result.returncode != 0:
            result_label.config(text=f"Error in {step}")
            return

    result_label.config(text="Done! Check /processed folder")

app = tk.Tk()
app.title("Pose Generator (Offline CPU)")

btn = tk.Button(app, text="Upload Image", command=select_image)
btn.pack(pady=20)

result_label = tk.Label(app, text="")
result_label.pack(pady=10)

app.mainloop()
