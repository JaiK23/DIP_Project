import cv2
import numpy as np

# Load the reference image in grayscale
img = cv2.imread('reference.png', cv2.IMREAD_GRAYSCALE)

# Check if the image was loaded successfully
if img is None:
    print("Error: Image not found or cannot be read.")
    exit()

# Create a kernel for the low-pass filter (smoothing)
kernel_size = 5  # Size of the filter kernel
kernel = np.ones((kernel_size, kernel_size), np.float32) / (kernel_size**2)

# Apply the low-pass filter using cv2.filter2D
low_pass_result = cv2.filter2D(img, -1, kernel)

# Display the results
cv2.imshow('Original Image', img)
cv2.imshow('Low-Pass Filter (Blurred) Image', low_pass_result)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Optional: Save the result
cv2.imwrite('low_pass_result.jpeg', low_pass_result)
