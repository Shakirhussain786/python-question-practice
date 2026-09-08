#image filtering process
#class 4th of python opencv module
import cv2

#guassian bular effect syntax
#bular_image = cv2.GaussianBlur(image , (kernel_sixe_x , kernel_size__y) , sigma)
#some important rules
#kernel_size_z and kernel_size_y both value must be odd number
#sigma mean value of bular # jitna value kam bular be kam jitna zyda bular be zyda

'''
image = cv2.imread("pic.png")

bular_image = cv2.GaussianBlur(image , (5,5),5)

cv2.imshow("orignal image ",image)
cv2.imshow("bular image ",bular_image)

cv2.waitKey()
cv2.destroyAllWindows()


#medium bular
#syntax 
# medium_bular = cv2.mediumbular(image ,kernel_sixe)

image = cv2.imread("pic.png")

medium_bular_image = cv2.medianBlur(image,2)

cv2.imshow("orignal image ",image)
cv2.imshow("bular image ",medium_bular_image)

cv2.waitKey()
cv2.destroyAllWindows()

#impor numpy as np

#sharping
#syntax 
#sharp_image = cv2.filter2d(image , ddepth , kernel)
#ddepth = value of death pexel value
import numpy as np

image = cv2.imread("pic.png")

sharp_kernel = np.array([ # this array will decide image will sharp
    [0, -1 ,0],
    [-1, 5 ,-1],
    [0, -1 ,0],
    
])
sharp_image = cv2.filter2D( image , -1 , sharp_kernel)

cv2.imshow("orignal image ",image)
cv2.imshow("sharpe image ",sharp_image)

cv2.waitKey()
cv2.destroyAllWindows()
'''