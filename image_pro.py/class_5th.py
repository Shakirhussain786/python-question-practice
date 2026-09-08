import cv2
import numpy as np

#class 5th
#edge detection and thresholding

#1.Canny edge detection 
#syntax
#edge = cv2.canny(image , threshould1 , threshould2)
'''
image = cv2.imread("pic.png",cv2.IMREAD_GRAYSCALE)
#cv2.imread_grayscale : mean convert my image into black i=and white format

edges = cv2.Canny(image , 50 ,150)

cv2.imshow("orignal image ",image)
cv2.imshow("edges image ",edges)

cv2.waitKey()
cv2.destroyAllWindows()

#2. thesh holding
#syntax 
# thresholded_image =  cv2.threshold(image ,thresh_value , max_value ,method)

image = cv2.imread("pic.png",cv2.IMREAD_GRAYSCALE)
#cv2.imread_grayscale : mean convert my image into black i=and white format

ret ,thresholded_image = cv2.threshold(image ,120 , 255 , cv2.THRESH_BINARY)
#thresh_binery convert image onlt into black and white format 


cv2.imshow("orignal image ",image)
cv2.imshow("thresholded image ",thresholded_image)

cv2.waitKey()
cv2.destroyAllWindows()



#bitwise types
#1.bitwise_and(imag1 , image2)
#2.bitwise_and(imag1 , image2)
#3.bitwise_and(imag1 , image2)

image_1 = np.zeros((300,300) ,dtype="uint8")
image_2 = np.zeros((300,300) ,dtype="uint8")

cv2.circle(image_1 , (150,150) , 100 ,255 ,-1)

cv2.rectangle(image_2 , (100,100), (250,250), 255, -1)

bitwise_and = cv2.bitwise_and(image_1 , image_2) # masking
bitwise_or = cv2.bitwise_or(image_1 , image_2) # for add or plus or group
bitwise_not = cv2.bitwise_not(image_1) # ise for reverse

#some important rule for this method:
#1.image1 and image2 size must be same (mean: height and width)
# use only with black and white 
# create first shape is must in this case and that is circle and rectangale shape

cv2.imshow("circle",image_1)
cv2.imshow("rectangle",image_2)
cv2.imshow("bitwise and",bitwise_and)
cv2.imshow("bitwise or",bitwise_or)
cv2.imshow("bitwise not",bitwise_not)

cv2.waitKey()
cv2.destroyAllWindows()

'''
image_1 = np.zeros((300,300) ,dtype="uint8")
image_2 = np.zeros((300,300) ,dtype="uint8")

for_saved = cv2.circle(image_1 , (150,150) , 100 ,255 ,-1)

cv2.imwrite("circle.png",for_saved)

cv2.waitKey()
cv2.destroyAllWindows()





