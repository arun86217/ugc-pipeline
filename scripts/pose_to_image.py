import torch
from diffusers import StableDiffusionControlNetPipeline, ControlNetModel
from PIL import Image

POSE_PATH = "../processed/pose.png"
OUTPUT_PATH = "../processed/generated.png"

controlnet = ControlNetModel.from_pretrained(
    "lllyasviel/sd-controlnet-openpose",
    torch_dtype=torch.float32
)

pipe = StableDiffusionControlNetPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    controlnet=controlnet,
    torch_dtype=torch.float32
)

pipe.to("cpu")

pose_image = Image.open(POSE_PATH).convert("RGB")

prompt = "high quality photo, realistic person, detailed skin, natural lighting"

image = pipe(
    prompt,
    image=pose_image,
    num_inference_steps=20
).images[0]

image.save(OUTPUT_PATH)
print("Generated image:", OUTPUT_PATH)
