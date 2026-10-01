import cv2
import numpy as np

image = cv2.imread('example.jpeg')
if image is None:
    raise FileNotFoundError("Could not read 'input.jpg'. Please check the file path.")

brightness_matrix = np.ones(image.shape, dtype="uint8") * 40
brightened_image = cv2.add(image, brightness_matrix)

ymin, ymax = 100, 400
xmin, xmax = 150, 450
cropped_image = brightened_image[ymin:ymax, xmin:xmax]

crop_h, crop_w = cropped_image.shape[:2]
crop_center = (crop_w // 2, crop_h // 2)
angle = 30
scale = 1.0

rotation_matrix = cv2.getRotationMatrix2D(crop_center, angle, scale)
final_processed_image = cv2.warpAffine(cropped_image, rotation_matrix, (crop_w, crop_h))

cv2.imwrite('processed_output.jpg', final_processed_image)

cv2.imshow('Original Image', image)
cv2.imshow('Final Processed Image', final_processed_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
