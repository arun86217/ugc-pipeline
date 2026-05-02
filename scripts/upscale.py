from PIL import Image

INPUT = "../processed/generated.png"
OUTPUT = "../processed/generated_1080p.png"

img = Image.open(INPUT)

img = img.resize((1080, 1080), Image.LANCZOS)

img.save(OUTPUT)
print("Upscaled to 1080p")
