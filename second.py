import cv2 as cv
import numpy as np

capture = cv.VideoCapture("Screen Recording 2026-08-26 155957.mp4")
while  True:
    isTrue , frame = capture.read()
    cv.imshow("Vedio ",frame)

    if cv.waitKey(20) & 0xff ==  ord('d'):
        break

capture.release()   
cv.destroyAllWindows()