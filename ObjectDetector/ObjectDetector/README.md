# Hand-Held Object Detector

Detects objects held in hand (pen, box, bottle, phone, etc.) using YOLOv8.

---

## Project Structure

```
ObjectDetector/
├── main.py              ← Run this to start detection
├── config.py            ← All settings (objects list, colors, thresholds)
├── requirements.txt     ← Python dependencies
├── README.md            ← This file
│
├── utils/
│   ├── detector.py      ← Core detection engine (class-based)
│   └── list_classes.py  ← Helper: print all 80 detectable class names
│
├── models/
│   └── yolov8n.pt       ← Put your downloaded model here
│
├── input/
│   └── (your images/videos go here)
│
└── output/
    └── (detected results saved here)
```

---

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download the YOLOv8 model into the models/ folder
#    (nano = fastest, good for real-time webcam)
wget -P models/ https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8n.pt
```

---

## Usage

```bash
# Live webcam detection
python main.py

# Detect in an image
python main.py --source input/photo.jpg

# Detect in a video
python main.py --source input/video.mp4

# Only show verified hand-held objects (hide everything else)
python main.py --verified-only

# Use a larger, more accurate model
python main.py --model models/yolov8s.pt

# Adjust confidence (lower = more detections)
python main.py --conf 0.3
```

**Webcam controls:** `q` = quit &nbsp;&nbsp; `s` = save snapshot to output/

---

## Customize detected objects

Open `config.py` and edit `HAND_HELD_OBJECTS`:

```python
HAND_HELD_OBJECTS = {
    "pen":        "Pen",
    "bottle":     "Bottle",
    "cell phone": "Phone",
    # add more COCO class names here ...
}
```

To see all 80 available class names your model knows:
```bash
python utils/list_classes.py
```

---

## Model sizes

| Model         | Speed    | Accuracy | Size  |
|---------------|----------|----------|-------|
| yolov8n.pt    | Fastest  | Good     | 6 MB  |
| yolov8s.pt    | Fast     | Better   | 22 MB |
| yolov8m.pt    | Medium   | Great    | 52 MB |
| yolov8l.pt    | Slower   | Best     | 87 MB |

Start with `yolov8n.pt` for webcam use.

---

## How it works

```
Frame from webcam/image/video
         │
         ▼
   YOLOv8 scans entire frame
   detects ALL 80 COCO objects
         │
         ▼
   Is it in HAND_HELD_OBJECTS?
     YES ──► Green box "VERIFIED"
      NO ──► Blue box  "other"
         │
         ▼
   Screen shows label + confidence %
   e.g.  Bottle  87%  [VERIFIED]
```
