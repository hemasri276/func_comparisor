# Shape detection module with improved logic
import cv2
import numpy as np

def detect_shapes(thresh_img):
    """
    Detect shapes in a thresholded image and extract their properties.
    Returns shapes with position, area, and shape type information.
    """
    contours, _ = cv2.findContours(
        thresh_img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    shapes = []
    
    # Minimum area threshold to filter out noise
    min_area = 300

    for cnt in contours:
        area = cv2.contourArea(cnt)
        
        # Skip very small contours (likely noise)
        if area < min_area:
            continue
            
        approx = cv2.approxPolyDP(cnt, 0.04 * cv2.arcLength(cnt, True), True)
        x, y, w, h = cv2.boundingRect(approx)
        
        # Classify shape based on number of vertices
        num_vertices = len(approx)
        if num_vertices == 4:
            # Check if it's a rectangle or square
            shape_type = "Process"
            aspect_ratio = float(w) / h if h > 0 else 0
        elif num_vertices == 3:
            shape_type = "Decision"
            aspect_ratio = 0
        elif num_vertices >= 5:
            # Could be circle or ellipse
            shape_type = "Terminal"
            aspect_ratio = float(w) / h if h > 0 else 0
        else:
            shape_type = "Unknown"
            aspect_ratio = 0

        shapes.append({
            "type": shape_type,
            "bbox": (x, y, w, h),
            "area": area,
            "vertices": num_vertices,
            "aspect_ratio": aspect_ratio,
            "center": (x + w // 2, y + h // 2),
            "position_group": classify_position(y)  # Top, Middle, Bottom
        })

    return shapes


def classify_position(y_coord):
    """Classify shape position vertically for flow analysis."""
    if y_coord < 100:
        return "top"
    elif y_coord < 500:
        return "middle"
    else:
        return "bottom"
