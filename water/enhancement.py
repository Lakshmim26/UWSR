import cv2
import numpy as np

def enhance_image(image):
    # Convert to BGR (OpenCV uses BGR by default)
    image_bgr = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    # Apply white balance
    balanced_image = cv2.xphoto.createSimpleWB().balanceWhite(image_bgr)

    # Convert enhanced image back to RGB
    enhanced_image_rgb = cv2.cvtColor(balanced_image, cv2.COLOR_BGR2RGB)

    # Add more enhancement techniques as needed, e.g., histogram equalization, etc.

    return enhanced_image_rgb