#class 6th
#topic : counters and shape detections

import numpy as np
import cv2

#1. FINDING AND DRAWING COUNTER IN OPEN OPENCV

#syntax 
# contours , hierarchy = cv2.findcontours(image mode , method)
'''
image = cv2.imread("circle.png")
gray = cv2.cvtColor(image , cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray , 150 , 155 , cv2.THRESH_BINARY)


#find counters
contours , heirarchy = cv2.findContours(thresh , cv2.RETR_TREE , cv2.CHAIN_APPROX_SIMPLE)

cv2.drawContours(image , contours ,-1 ,(255,0,0), 3)

cv2.imshow("contours",image)
cv2.waitKey(0)
cv2.destroyAllWindows()

'''


