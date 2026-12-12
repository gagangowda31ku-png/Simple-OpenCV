import cv2 as cv
import numpy as np
image = cv.imread(r"Opencv\build.jpg")
cv.imshow("Image" , image)

blank = np.zeros(((image.shape[:2])) , dtype = 'uint8')
cv.imshow("Blank ",blank)

mask = cv.circle(blank , (image.shape[1]//2 , image.shape[0]//2) ,250 , 25 , -1)
cv.imshow("Circle" , mask)

bit = cv.bitwise_and(image , image , mask =  mask)
cv.imshow("Bitwise",bit)

cv.waitKey(0)

