import cv2
# Load an image
img = cv2.imread('reference.png')

# Apply Median Blur
median_blur = cv2.medianBlur(img, 5)

# Display the result
cv2.imshow("Median Blur", median_blur)
cv2.waitKey(0)
cv2.destroyAllWindows()
