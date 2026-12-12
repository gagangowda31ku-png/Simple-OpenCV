import cv2 as cv
import numpy as np

image =  cv.imread("Opencv\cats2.png")

cv.imshow("Image" , image)

blank = np.zeros((400 , 400 , 3) , dtype = 'uint8')
cv.imshow("Blank ",blank)

retangle = blank.copy()
cv.rectangle(retangle, (30,30) , (400 -30,400-30) , (0,255,0) , -1)
cv.imshow("retangle " , retangle)

circle = blank.copy()
cv.circle(circle , (200 , 200) , 200 , (0,255,0) , -1)
cv.imshow("Circle" , circle)

bit = cv.bitwise_and(retangle , circle)
cv.imshow("Bitwise AND" , bit)
cv.waitKey(0)