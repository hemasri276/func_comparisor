import cv2
import numpy as np

try:
    import pytesseract
    TESSERACT_AVAILABLE = True
except ImportError:
    TESSERACT_AVAILABLE = False

def extract_text(image, shapes):
    """
    Extract text from flowchart shapes using OCR.
    Falls back to shape-based identification if Tesseract unavailable.
    """
    nodes = []

    for idx, shape in enumerate(shapes):
        x, y, w, h = shape["bbox"]
        
        # Ensure coordinates are valid
        x = max(0, x)
        y = max(0, y)
        w = min(w, image.shape[1] - x) if image.shape[1] > x else w
        h = min(h, image.shape[0] - y) if image.shape[0] > y else h
        
        if w <= 0 or h <= 0:
            # Skip invalid regions
            text = f"Shape_{idx}"
        else:
            roi = image[y:y+h, x:x+w]
            
            # Try to extract text
            text = ""
            if TESSERACT_AVAILABLE:
                try:
                    text = pytesseract.image_to_string(roi, config="--psm 6")
                except Exception as e:
                    text = f"{shape['type']}_{idx}"
            else:
                # Generate descriptive text based on shape type and position
                text = f"{shape['type']}_{idx}"
            
            text = text.strip() if text else f"{shape['type']}_{idx}"

        nodes.append({
            "id": f"N{idx}",
            "type": shape["type"],
            "text": text,
            "center": shape.get("center", (x + w//2, y + h//2)),
            "bbox": shape["bbox"]
        })

    return nodes
