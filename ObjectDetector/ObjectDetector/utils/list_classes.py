"""
utils/list_classes.py
Run this to see all 80 COCO class names your model can detect.
Useful when adding new objects to HAND_HELD_OBJECTS in config.py

Usage:
    python utils/list_classes.py
"""

import sys
sys.path.insert(0, "..")

from config import MODEL_PATH

def main():
    try:
        from ultralytics import YOLO
    except ImportError:
        sys.exit("Run: pip install ultralytics")

    model = YOLO(MODEL_PATH)
    print("\nAll detectable COCO classes:\n")
    for idx, name in model.names.items():
        print(f"  {idx:3d}  {name}")
    print(f"\nTotal: {len(model.names)} classes")


if __name__ == "__main__":
    main()
