import cv2
import numpy as np
from insightface.app import FaceAnalysis

app = FaceAnalysis(name="buffalo_l", root="../models")
app.prepare(ctx_id=-1)

def get_face_embedding(image_path):
    img = cv2.imread(image_path)
    if img is None:
        return None
    faces = app.get(img)
    if not faces:
        return None
    return faces[0].embedding

def compare_faces(img1, img2):
    emb1 = get_face_embedding(img1)
    emb2 = get_face_embedding(img2)

    if emb1 is None or emb2 is None:
        return 0.0

    sim = np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
    return float(sim)
