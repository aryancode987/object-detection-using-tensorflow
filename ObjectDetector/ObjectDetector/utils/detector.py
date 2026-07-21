"""
utils/detector.py — Core detection engine.
Handles model loading, inference, and running on webcam/image/video.
"""

import sys
import time
from pathlib import Path

import cv2
from config import (
    HAND_HELD_OBJECTS,
    COLOR_VERIFIED, COLOR_OTHER, COLOR_TEXT_BG,
    SHOW_FPS, SNAPSHOT_DIR
)


class ObjectDetector:
    """
    Detects and verifies hand-held objects using YOLOv8.
    """

    def __init__(self, model_path: str, conf: float, verified_only: bool = False):
        self.conf = conf
        self.verified_only = verified_only
        self.model = self._load_model(model_path)

    # ------------------------------------------------------------------
    # Model loading
    # ------------------------------------------------------------------

    def _load_model(self, model_path: str):
        try:
            from ultralytics import YOLO
        except ImportError:
            sys.exit("[ERROR] Run: pip install ultralytics")

        path = Path(model_path)
        if not path.exists():
            print(f"[INFO] Model not found at {model_path}. Attempting auto-download...")

        print(f"[INFO] Loading model: {model_path}")
        model = YOLO(str(model_path))
        print("[INFO] Model ready.")
        return model

    # ------------------------------------------------------------------
    # Public run method — routes to image / video / webcam
    # ------------------------------------------------------------------

    def run(self, source: str):
        source_lower = str(source).lower()
        if source_lower.endswith((".jpg", ".jpeg", ".png", ".bmp", ".webp")):
            self._run_image(source)
        else:
            cam_index = int(source) if str(source).isdigit() else source
            self._run_video(cam_index)

    # ------------------------------------------------------------------
    # Image detection
    # ------------------------------------------------------------------

    def _run_image(self, path: str):
        print(f"[INFO] Detecting in image: {path}")
        frame = cv2.imread(path)
        if frame is None:
            sys.exit(f"[ERROR] Cannot read image: {path}")

        annotated, labels = self._process_frame(frame)
        print(f"[RESULT] Hand-held objects found: {labels or ['none']}")

        out_path = str(Path(SNAPSHOT_DIR) / (Path(path).stem + "_detected.jpg"))
        Path(SNAPSHOT_DIR).mkdir(exist_ok=True)
        cv2.imwrite(out_path, annotated)
        print(f"[INFO] Saved to: {out_path}")

        cv2.imshow("Object Detector — press any key to close", annotated)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    # ------------------------------------------------------------------
    # Video / webcam detection
    # ------------------------------------------------------------------

    def _run_video(self, source):
        print(f"[INFO] Opening source: {source}")
        cap = cv2.VideoCapture(source)
        if not cap.isOpened():
            sys.exit(f"[ERROR] Cannot open: {source}")

        fps, frame_count = 0.0, 0
        t_start = time.time()
        Path(SNAPSHOT_DIR).mkdir(exist_ok=True)

        print("[INFO] Running. Controls: q=quit  s=snapshot")

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            annotated, labels = self._process_frame(frame)
            frame_count += 1

            # Rolling FPS every 10 frames
            if frame_count % 10 == 0:
                elapsed = time.time() - t_start
                fps = 10.0 / elapsed if elapsed else 0
                t_start = time.time()

            if SHOW_FPS:
                self._draw_fps(annotated, fps)
            self._draw_summary(annotated, labels)

            cv2.imshow("Hand-Held Object Detector  [q=quit  s=snapshot]", annotated)

            key = cv2.waitKey(1) & 0xFF
            if key == ord("q"):
                break
            elif key == ord("s"):
                snap = str(Path(SNAPSHOT_DIR) / f"snapshot_{int(time.time())}.jpg")
                cv2.imwrite(snap, annotated)
                print(f"[INFO] Snapshot: {snap}")

        cap.release()
        cv2.destroyAllWindows()
        print("[INFO] Stopped.")

    # ------------------------------------------------------------------
    # Frame processing
    # ------------------------------------------------------------------

    def _process_frame(self, frame):
        results = self.model(frame, conf=self.conf, verbose=False)[0]
        verified_labels = []

        for box in results.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            conf   = float(box.conf[0])
            cls_id = int(box.cls[0])
            cls_name = self.model.names[cls_id]

            verified, display_label = self._check_hand_held(cls_name)

            if verified:
                verified_labels.append(display_label)

            if verified or not self.verified_only:
                self._draw_box(frame, x1, y1, x2, y2,
                               display_label, conf, verified)

        return frame, verified_labels

    # ------------------------------------------------------------------
    # Hand-held object check
    # ------------------------------------------------------------------

    @staticmethod
    def _check_hand_held(cls_name: str) -> tuple:
        label = HAND_HELD_OBJECTS.get(cls_name.lower())
        return (label is not None, label or cls_name)

    # ------------------------------------------------------------------
    # Drawing helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _draw_box(frame, x1, y1, x2, y2, label, conf, verified):
        color = COLOR_VERIFIED if verified else COLOR_OTHER
        thickness = 2 if verified else 1
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness)

        status = "VERIFIED" if verified else "other"
        text = f"{label}  {conf:.0%}  [{status}]"
        font = cv2.FONT_HERSHEY_SIMPLEX
        scale, bold = 0.55, 1
        (tw, th), bl = cv2.getTextSize(text, font, scale, bold)
        ty = max(y1 - 6, th + 4)
        cv2.rectangle(frame,
                      (x1, ty - th - bl - 2), (x1 + tw + 4, ty + 2),
                      COLOR_TEXT_BG, -1)
        cv2.putText(frame, text, (x1 + 2, ty - bl),
                    font, scale, color, bold, cv2.LINE_AA)

    @staticmethod
    def _draw_fps(frame, fps):
        cv2.putText(frame, f"FPS: {fps:.1f}", (10, 24),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1, cv2.LINE_AA)

    @staticmethod
    def _draw_summary(frame, labels):
        if labels:
            h = frame.shape[0]
            text = "In hand: " + ", ".join(labels)
            cv2.putText(frame, text, (10, h - 12),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, COLOR_VERIFIED, 1, cv2.LINE_AA)
