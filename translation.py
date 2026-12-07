import cv2 as cv
import numpy as np

image = cv.imread("cats.png")
cv.imshow("Original Image" , image)

resized_img = cv.resize(image , (400 , 400) , cv.INTER_AREA)
cv.imshow("Resized Image: ",resized_img)
def rotate(image , angle: int , rotate_point=None):
    dimension = image.shape[:2]
    if rotate_point is None:
        rotate_point = (image.shape[1] // 2 , image.shape[0] // 2)
    rotateMat = cv.getRotationMatrix2D(angle = angle , center = rotate_point , scale = 1)
    return cv.warpAffine(image ,   rotateMat , dimension)


rotated_image = rotate(resized_img , 90)
cv.imshow("Roatated Image" , rotated_image)
cv.waitKey(0)
cv.destroyAllWindows()
