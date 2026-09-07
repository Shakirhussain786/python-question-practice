# openCV class 2
import cv2

'''
img = cv2.imread("C:\python question practice\image_pro.py\pic.png")


if img is None:
    print("error")
else:
    resized = cv2.resize(img,(500,500))

    #cv2.imshow("orgnal image",img)
    #cv2.imshow("resize image",resized)

    print("orignal shape:",img.shape)
    print("resize shape:",resized.shape)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

#croping from image

img = cv2.imread("C:\python question practice\image_pro.py\pic.png")

if img is None:
    print("error")
else:
    crop = img[40:180,120:250] # numpy slicing ka ulta hai cv2 main phly coloumns ko phr rows ko target karty hai

    cv2.imshow("orignal image",img)
    cv2.imshow("crop image",crop)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# rotation in opencv
#santax of rotation

# cv2.getRotationMatrix2D(center,angle,scale) # forst we have to find the center value of a image
# cv2.warpAffine(image , center , (width,height))


img = cv2.imread("C:\python question practice\image_pro.py\pic.png")

if img is None:
    print("error")
else:

    (height,width) = img.shape[:2]

    center_point = (width//2,height//2) # use to find the mid point of any image

    m = cv2.getRotationMatrix2D(center_point , 180, 1.0)
    rotate = cv2.warpAffine(img , m ,(height,width))

    cv2.imshow("orignal",img)
    cv2.imshow("rotate 90 angle",rotate)

    cv2.waitKey(0)
    cv2.destroyAllWindows()



#image flip in opencv
# flip method sentax 
# cv2.flip(image,0) zero means = top to bottom side flip
# cv2.flip(image,1)  1 means = lift to right side flip
# cv2.flip(image,-1)    -1 mean flip from both sides (right side flip and bottom side flip)


img = cv2.imread("C:\python question practice\image_pro.py\okey.png")

if img is None:
    print("error")
else:

    flip_horizental = cv2.flip(img, 1)
    flip_vartical = cv2.flip(img, 0)
    flip_both = cv2.flip(img , -1)

    cv2.imshow("orginal" , img)
    cv2.imshow("horizental" , flip_horizental)
    cv2.imshow("vartical" , flip_vartical)
    cv2.imshow("both sides" , flip_both)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

# drawing method on any image
#like ( circle , square ,  line , text )
# santax 
# cv2.line( imsge , point1 , point2 , color ,thickness)

img = cv2.imread("pic.png")

if img is None:
    print("error")
else:

    point_1 = (170,100)
    point_2 = (170,100)
    color = (255,0,0)
    thickness = 8

    cv2.line(img , point_1 , point_2,color , thickness)


    cv2.imshow("line drawing ",img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# drwaing rectangle 
#santax cv2.rectangle(imgage , point1 , point2 , thickness)


img = cv2.imread("pic.png")

if img is None:
    print("error")
else:

    point_1 = (130,50)
    point_2 = (250,180)

    color = (0,0,255)
    thickness = 2

    cv2.rectangle(img , point_1 , point_2,color , thickness)


    cv2.imshow("rectangle drawing ",img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

  
# drwaing circle

#santax cv2.rectangle(imgage , center , radius , color , thickness)

img = cv2.imread("pic.png")

if img is None:
    print("error")
else:

    center = (185,120)
    radius = 50
    color = (0,0,255)

    color = (0,0,255)
    thickness = 2

    cv2.circle(img , center , radius , color , thickness)


    cv2.imshow("circle drawing ",img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
      '''

# adding text method
# santax
# cv2.putText(image ,text-msg , org ,font , fonscale , color , thickness )


img = cv2.imread("pic.png")

if img is None:
    print("error")
else:
    text = "eye tracking system"
    org = (215,105)
    font = cv2.FONT_HERSHEY_PLAIN
    fonscale = 1.0
    color = (0,255,0)
    thickness = 2

    cv2.putText(img , text , org , font , fonscale, color , thickness)

    cv2.imshow("circle drawing ",img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

