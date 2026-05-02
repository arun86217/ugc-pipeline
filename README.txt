# filename: README.txt

OFFLINE POSE + VIDEO UGC PIPELINE (CPU ONLY)

===========================================
IMPORTANT: USE VIRTUAL ENVIRONMENT (VENV)
===========================================

DO NOT install dependencies globally.

-------------------------------------------
SETUP (WINDOWS)
-------------------------------------------

1. Create virtual environment:

python -m venv venv

2. Activate venv:

venv\Scripts\activate

3. Install dependencies:

pip install -r requirements.txt

-------------------------------------------
INPUT FILES
-------------------------------------------

Put files inside:

input_media\

Required:
- input.jpg  (for pose pipeline)
- input.mp4  (for video pipeline)

-------------------------------------------
RUN UI (EASY MODE)
-------------------------------------------

run_ui_app.bat

Then:
- Upload image
- Processing runs automatically
- Output saved in /processed

-------------------------------------------
MANUAL RUN (ADVANCED)
-------------------------------------------

cd scripts

POSE PIPELINE:
python pose_extract.py
python pose_to_image_fast.py
python upscale.py

VIDEO PIPELINE:
python copy_video.py
python transform_video.py
python augment_video.py

-------------------------------------------
OUTPUT
-------------------------------------------

processed\                → generated images
processed_variations\     → video outputs
captions\                 → captions JSON
metadata\                 → metadata JSON

-------------------------------------------
MODES
-------------------------------------------

1. WARP (FASTEST)
- No AI
- Instant
- Low quality

2. ONNX (FAST + CPU)
- Medium quality
- Requires model file

3. DIFFUSION (SLOW)
- Best quality (CPU limit)

-------------------------------------------
MODEL REQUIREMENT
-------------------------------------------

Place ONNX model manually:

models\sd15_openpose_opt.onnx

-------------------------------------------
FACE CONSISTENCY
-------------------------------------------

Compare identity similarity:

python

from scripts.face_consistency import compare_faces
print(compare_faces("img1.jpg", "img2.jpg"))

-------------------------------------------
LIMITATIONS
-------------------------------------------

- CPU only → slower performance
- No GPU acceleration
- ONNX pipeline simplified
- No perfect identity consistency
- No direct platform automation

-------------------------------------------
TROUBLESHOOT
-------------------------------------------

1. "No module found"
→ Ensure venv is activated

2. Slow generation
→ Use ONNX or warp mode

3. No output
→ Check input files exist

4. Model error
→ Ensure ONNX file is in /models

-------------------------------------------
SUMMARY
-------------------------------------------

This is a fully offline system for:

- Pose-based image generation
- Video replication
- Content variation

Runs entirely on CPU using venv.