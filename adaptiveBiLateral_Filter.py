import cv2

# Load the noisy image in grayscale
image = cv2.imread('reference.png', cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Image not found or cannot be loaded.")
    exit()

# Apply Adaptive Bilateral Filter
# Parameters: diameter=15, sigmaColor=75, sigmaSpace=75
filtered_image = cv2.bilateralFilter(image, 15, 75, 75)

# Display the original and filtered images
cv2.imshow('Original Image', image)
cv2.imshow('Adaptive Filtered Image', filtered_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Optional: Save the filtered image
cv2.imwrite('filtered_image.jpg', filtered_image)
