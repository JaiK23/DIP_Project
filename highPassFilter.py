import cv2
import numpy as np

# Load the reference image in grayscale
img = cv2.imread('reference.png', cv2.IMREAD_GRAYSCALE)

# Check if the image was loaded successfully
if img is None:
    print("Error: Image not found or cannot be read.")
    exit()

# Create a kernel for the high-pass filter
kernel = np.array([[-1, -1, -1],
                   [-1,  8, -1],
                   [-1, -1, -1]])

# Apply the high-pass filter using cv2.filter2D
high_pass_result = cv2.filter2D(img, -1, kernel)

# Display the results
cv2.imshow('Original Image', img)
cv2.imshow('High-Pass Filter (Edge Enhanced) Image', high_pass_result)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Optional: Save the result
cv2.imwrite('high_pass_result.jpeg', high_pass_result)
