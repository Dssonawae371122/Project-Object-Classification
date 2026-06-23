import cv2
import json
import os
import numpy as np
from ultralytics import YOLO
from tkinter import Tk, filedialog

# ================= CONFIG =================
# VIDEO_PATH = "road.mp4"

# ================= VIDEO SELECT =================
Tk().withdraw()  # Hide main Tk window

VIDEO_PATH = filedialog.askopenfilename(
    title="Select Video File",
    filetypes=[("Video Files", "*.mp4 *.avi *.mov *.mkv")]
)

if not VIDEO_PATH:
    print("No video selected. Exiting...")
    exit()



MODEL_NAME = "yolov8m.pt"
CONFIDENCE = 0.4

FRAME_WIDTH = 960
FRAME_HEIGHT = 540

POLYGON_FILE = "roi_polygon.json"
# ==========================================

# Load YOLO model
model = YOLO(MODEL_NAME)

# Open video
cap = cv2.VideoCapture(VIDEO_PATH)
fps = cap.get(cv2.CAP_PROP_FPS)
delay = int(1000 / fps) if fps > 0 else 30

# Polygon state
points = []
roi_polygon = None
drawing_done = False

# ================= FILTER MODES =================
CLASS_MAP = {
    "A": [0, 2, 3, 5, 7, 15, 16, 17, 18, 19],  # All
    "2": [3],      # Bike
    "4": [2],      # Car
    "T": [7],      # Truck
    "B": [5],      # Bus
    "H": [0],      # Human
    "N": [15, 16, 17, 18, 19],  # Animals
}
current_mode = "A"

mode_names = {
    "A": "ALL",
    "2": "Bike",
    "4": "Car",
    "T": "Truck",
    "B": "Bus",
    "H": "Human",
    "N": "Animals"
}

# ================= MOUSE =================
def mouse_click(event, x, y, flags, param):
    global points, roi_polygon, drawing_done

    if event == cv2.EVENT_LBUTTONDOWN and not drawing_done:
        if len(points) < 4:
            points.append((x, y))
            print(f"Point {len(points)}: {(x, y)}")

        if len(points) == 4:
            roi_polygon = np.array(points, np.int32)
            with open(POLYGON_FILE, "w") as f:
                json.dump(points, f)
            drawing_done = True
            print("Polygon auto-saved and activated")

# ================= UTILS =================
def reset_polygon():
    global points, roi_polygon, drawing_done
    points = []
    roi_polygon = None
    drawing_done = False
    if os.path.exists(POLYGON_FILE):
        os.remove(POLYGON_FILE)
    print("Polygon reset")

def point_inside_polygon(point, polygon):
    return cv2.pointPolygonTest(polygon, point, False) >= 0

# Load saved polygon
if os.path.exists(POLYGON_FILE):
    with open(POLYGON_FILE, "r") as f:
        roi_polygon = np.array(json.load(f), np.int32)
        drawing_done = True
        print("Polygon loaded from file")

cv2.namedWindow("Smart Detection")
cv2.setMouseCallback("Smart Detection", mouse_click)

# ================= MAIN LOOP =================
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (FRAME_WIDTH, FRAME_HEIGHT))

    # -------- DRAW MODE --------
    if not drawing_done:
        for i, p in enumerate(points):
            cv2.circle(frame, p, 6, (255, 0, 0), -1)
            cv2.putText(frame, str(i + 1),
                        (p[0] + 5, p[1] - 5),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5, (255, 255, 255), 2)

        if len(points) > 1:
            cv2.polylines(frame, [np.array(points)], False, (255, 0, 0), 2)

    # -------- DETECTION MODE --------
    else:
        cv2.polylines(frame, [roi_polygon], True, (255, 0, 0), 2)

        classes = CLASS_MAP[current_mode]

        results = model(frame, conf=CONFIDENCE,
                        classes=classes, verbose=False)

        for r in results:
            for box in r.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cls_id = int(box.cls[0])
                label = model.names[cls_id]

                cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

                if point_inside_polygon((cx, cy), roi_polygon):
                    color = (0, 0, 255)
                    status = "IN"
                else:
                    color = (0, 255, 0)
                    status = "OUT"

                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                cv2.circle(frame, (cx, cy), 4, (0, 255, 255), -1)

                cv2.putText(frame,
                            f"{label}",
                            (x1, y1 - 5),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.5, color, 2)

    # ================= TOP BAR UI =================
    ui_text = (
        f"Mode: {mode_names[current_mode]}  |  "
        "2=Bike  4=Car  T=Truck  B=Bus  H=Human  N=Animals  |  "
        "R=Reset  Q=Quit"
    )

    # Background bar
    cv2.rectangle(frame, (0, 0), (FRAME_WIDTH, 40), (0, 0, 0), -1)

    # Text
    cv2.putText(frame,
                ui_text,
                (10, 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (255, 255, 255),
                1)

    cv2.imshow("Smart Detection", frame)

    key = cv2.waitKey(delay) & 0xFF

    # Mode switching
    if key in [ord('a'), ord('2'), ord('4'), ord('t'), ord('b'), ord('h'), ord('n')]:
        current_mode = chr(key).upper()
        print(f"Switched to mode: {current_mode}")

    if key == ord('r'):
        reset_polygon()

    if key == ord('q') or key == 27:
        break

cap.release()
cv2.destroyAllWindows()