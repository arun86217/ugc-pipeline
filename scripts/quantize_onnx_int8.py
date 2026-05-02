import os
from onnxruntime.quantization import quantize_dynamic, QuantType

INPUT_MODEL = "../models/sd15_openpose_opt.onnx"
OUTPUT_MODEL = "../models/sd15_openpose_int8.onnx"

if not os.path.exists(INPUT_MODEL):
    raise FileNotFoundError("Input ONNX model not found")

print("Starting INT8 quantization...")

quantize_dynamic(
    model_input=INPUT_MODEL,
    model_output=OUTPUT_MODEL,
    weight_type=QuantType.QInt8
)

print("INT8 model saved to:", OUTPUT_MODEL)
