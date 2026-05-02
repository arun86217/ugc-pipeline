import os
import json
import cv2
from PIL import Image

DATA = {}

for file in os.listdir("../processed"):
    path = os.path.join("../processed", file)
    
    if file.endswith(".mp4"):
        cap = cv2.VideoCapture(path)
        fps = cap.get(cv2.CAP_PROP_FPS)
        frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)
        duration = frames / fps if fps else 0
        
        DATA[file] = {"type": "video", "duration": duration}
        cap.release()
    
    else:
        img = Image.open(path)
        DATA[file] = {"type": "image", "size": img.size}

with open("../metadata/data.json", "w") as f:
    json.dump(DATA, f, indent=2)

print("Metadata extracted.")
📅 4. Upload Scheduler Prep (CSV)
