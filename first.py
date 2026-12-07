import cv2 as cv
import numpy as np

# Load an image
image = cv.imread("wall2.jpg")
cv.imshow("Image ",image)
cv.waitKey(0)

cv.destroyAllWindows()