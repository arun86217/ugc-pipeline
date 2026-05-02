import onnxruntime as ort
import numpy as np
from PIL import Image
import os

MODEL_PATH = "../models/sd15_openpose_opt.onnx"
POSE_PATH = "../processed/pose.png"
OUTPUT_PATH = "../processed/generated_fast_onnx.png"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("ONNX model not found")

if not os.path.exists(POSE_PATH):
    raise FileNotFoundError("Pose image not found")

session = ort.InferenceSession(
    MODEL_PATH,
    providers=["CPUExecutionProvider"]
)

img = Image.open(POSE_PATH).convert("RGB").resize((512, 512))
img = np.array(img).astype(np.float32) / 255.0
img = np.transpose(img, (2, 0, 1))[None, :]

prompt = np.random.randn(1, 77, 768).astype(np.float32)

outputs = session.run(None, {
    "image": img,
    "prompt_embeds": prompt
})

out = outputs[0][0]
out = np.transpose(out, (1, 2, 0))
out = (out * 255).clip(0, 255).astype(np.uint8)

Image.fromarray(out).save(OUTPUT_PATH)
print("Ultra-fast ONNX output saved")
