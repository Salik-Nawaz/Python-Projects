import cv2
import os
image = cv2.imread(r"E:\VS Code\Ausswise 2026.jpg")
if image is None:
    raise FileNotFoundError("Image not found. Check the file path and name.")

#Coordinates of the region to blur (x1, y1, x2, y2)
x1, y1, x2, y2 = 500, 500, 1000, 1000  
roi = image[y1:y2, x1:x2]
blurred_roi = cv2.GaussianBlur(roi, (51, 51), 0)
image[y1:y2, x1:x2] = blurred_roi
# Save the blurred image
output_folder = r"E:\VS Code"
os.makedirs(output_folder, exist_ok=True)
cv2.imwrite(os.path.join(output_folder, "blurred_output.jpg"), image)
cv2.imwrite('blurred_output.jpg', image)