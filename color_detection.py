import cv2
import numpy as np

# Predefined HSV color ranges for cube stickers
COLOR_RANGES = {
    "W": ([0, 0, 200], [180, 30, 255]),
    "Y": ([20, 100, 100], [30, 255, 255]),
    "R": ([0, 100, 100], [10, 255, 255]),
    "O": ([10, 100, 100], [20, 255, 255]),
    "G": ([35, 100, 100], [85, 255, 255]),
    "B": ([85, 100, 100], [135, 255, 255])
}

def detect_face_colors(img_path):
    img = cv2.imread(img_path)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Assuming fixed 3x3 grid for simplicity
    height, width, _ = img.shape
    sq_h, sq_w = height // 3, width // 3
    
    face_colors = ""
    
    for row in range(3):
        for col in range(3):
            x1, y1 = col * sq_w, row * sq_h
            roi = hsv[y1:y1 + sq_h, x1:x1 + sq_w]
            avg_color = np.mean(roi, axis=(0, 1))
            
            face_colors += match_color(avg_color)
    return face_colors

def match_color(hsv_val):
    h, s, v = hsv_val
    for color, (lower, upper) in COLOR_RANGES.items():
        lower = np.array(lower)
        upper = np.array(upper)
        if lower[0] <= h <= upper[0]:
            return color
    return "W"
