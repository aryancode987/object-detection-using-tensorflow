"""
ObjectDetector — Main Entry Point
Run this file to start detection.

Usage:
    python main.py                        # webcam
    python main.py --source input/img.jpg # image
    python main.py --source input/vid.mp4 # video
    python main.py --verified-only        # only show hand-held objects
"""

import argparse
from utils.detector import ObjectDetector
from config import CONFIDENCE_THRESHOLD, MODEL_PATH


def parse_args():
    parser = argparse.ArgumentParser(description="Hand-Held Object Detector")
    parser.add_argument("--source", default="0",
                        help="0=webcam, or path to image/video")
    parser.add_argument("--model", default=MODEL_PATH,
                        help="Path to YOLOv8 .pt model file")
    parser.add_argument("--conf", type=float, default=CONFIDENCE_THRESHOLD,
                        help="Confidence threshold (0.0 to 1.0)")
    parser.add_argument("--verified-only", action="store_true",
                        help="Only show verified hand-held objects")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    detector = ObjectDetector(
        model_path=args.model,
        conf=args.conf,
        verified_only=args.verified_only
    )
    detector.run(source=args.source)
