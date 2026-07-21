"""
config.py — All project settings live here.
Change these values to customize the detector.
"""

# ---------------------------------------------------------------------------
# Model settings
# ---------------------------------------------------------------------------
MODEL_PATH = "models/yolov8n.pt"   # path to your downloaded .pt file

# Confidence threshold: 0.0 (detect everything) to 1.0 (very strict)
CONFIDENCE_THRESHOLD = 0.45

# ---------------------------------------------------------------------------
# Display settings
# ---------------------------------------------------------------------------
SHOW_FPS          = True    # show frames-per-second counter on screen
SHOW_ALL_OBJECTS  = True    # show non-hand-held objects in blue (False = hide them)
SNAPSHOT_DIR      = "output"  # folder where snapshots are saved

# Box colors (BGR format for OpenCV)
COLOR_VERIFIED = (0, 220, 80)    # green  — verified hand-held object
COLOR_OTHER    = (80, 80, 220)   # blue   — detected but not hand-held
COLOR_TEXT_BG  = (20, 20, 20)    # dark background behind text labels

# ---------------------------------------------------------------------------
# Hand-held objects list
# Keys   = COCO class name (must match exactly)
# Values = friendly display label shown on screen
# ---------------------------------------------------------------------------
HAND_HELD_OBJECTS = {
    "pen":           "Pen",
    "pencil":        "Pencil",
    "book":          "Book / Notebook",
    "bottle":        "Bottle",
    "cup":           "Cup",
    "cell phone":    "Phone",
    "scissors":      "Scissors",
    "remote":        "Remote Control",
    "mouse":         "Mouse",
    "knife":         "Knife",
    "fork":          "Fork",
    "spoon":         "Spoon",
    "banana":        "Banana",
    "apple":         "Apple",
    "orange":        "Orange",
    "toothbrush":    "Toothbrush",
    "keyboard":      "Keyboard",
    "laptop":        "Laptop",
    "umbrella":      "Umbrella",
    "handbag":       "Handbag",
    "suitcase":      "Suitcase / Box",
    "backpack":      "Backpack",
    "tie":           "Tie",
    "clock":         "Clock",
    "vase":          "Vase",
    "bowl":          "Bowl",
    "wine glass":    "Wine Glass",
    "baseball bat":  "Baseball Bat",
    "tennis racket": "Tennis Racket",
    "frisbee":       "Frisbee",
    "sports ball":   "Ball",
    "hot dog":       "Hot Dog",
    "pizza":         "Pizza",
    "donut":         "Donut",
    "cake":          "Cake",
    "sandwich":      "Sandwich",
    "carrot":        "Carrot",
    "broccoli":      "Broccoli",
    "potted plant":  "Plant",
    "teddy bear":    "Teddy Bear",
    "hair drier":    "Hair Dryer",
}
