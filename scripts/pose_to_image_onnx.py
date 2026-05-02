import onnxruntime as ort
import numpy as np
from PIL import Image
import os

MODEL_PATH = "../models/sd15_openpose_opt.onnx"
POSE_PATH = "../processed/pose.png"
OUTPUT_PATH = "../processed/generated_onnx.png"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Missing ONNX model")

if not os.path.exists(POSE_PATH):
    raise FileNotFoundError("Missing pose image")

session = ort.InferenceSession(
    MODEL_PATH,
    providers=["CPUExecutionProvider"]
)

input_names = [i.name for i in session.get_inputs()]
print("Inputs:", input_names)
