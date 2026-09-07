import cv2
import numpy as np
import pandas as pd


'''
image = cv2.imread("image_pro.py\pic.png")

if image is None:
    print("error: image is not found!")
else:
    print("image loded successfully...")
    cv2.imshow("window title",image) #use to show image with title
    cv2.waitKey(0) # use for untill user not click any button
    cv2.destroyAllWindows() # use for close to cut image window after open
   

image = cv2.imread("image_pro.py\pic.png")

if image is not None:
    success = cv2.imwrite("output_python_pic.png",image)
    if success:
        print("image saved...")
        
    else:
        print("failed...")
else:
    print("image not found")

 

image = cv2.imread("image_pro.py\pic.png") 

if image is not None:
    h,w,c = image.shape # h mean height w mean width c mean color (red,blue,green)
    print(f"image loaded successfuly...\nimage height : {h}\nimage width : {w}\nimage color : {c}")
else:
    print("image not loaded...") 

       
 
image = cv2.imread("image_pro.py\pic.png") 

if image is not None:
    gray = cv2.cvtColor(image,cv2.COLOR_BGRA2GRAY)
    cv2.imshow("gray color",gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("image not found...!")



#practice time

image = cv2.imread("image_pro.py\pic.png") 

if image is not None:
    gray = cv2.cvtColor(image,cv2.COLOR_BGRA2GRAY)

    for_saved = cv2.imwrite("saved image",gray)
    if for_saved:
        print("image saved...")
    else:
        print("image not saved...!")
        
    cv2.imshow("gray image",gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("image not found...!")


def save(main_img):
    title = input("Enter file name:").lower()
    img_read = cv2.imread(main_img)
    image1 = cv2.imwrite(title,img_read)
    if image1:
        print("saved...")
    else:
        print("error")

def show(main_img):
    title = input("Enter image title: ").lower()
    image2 = cv2.imread(main_img)
    cv2.imshow(title,image2)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

while True:
    image = input("Enter image location:").lower()

    if image is not None:
        print("image loaded...")
    else:
        print("image not found...!")

    print("\n----simple image project---")
    print("1.save")
    print("2.show")
    print("3.exit")

    option = int(input("choose options:"))

    if option == 1:
        save(image)
    elif option == 2:
        show(image)
    elif option == 3:
        print("closed...")
        break
    else:
        print("invalid choose...")
        #practice complete

#image tranformation and manuplulation

image = cv2.imread("image_pro.py\pic.png") 



resized = cv2.resize(image, (500,500))

print(image.shape)


cv2.imshow("before : ",image)
cv2.imshow("after : ",resized)
cv2.waitKey(0)
cv2.destroyAllWindows()



image = cv2.imread("C:\python question practice\image_pro.py\pic.png")

if image is None:
    print("image not found...")
else:
    cv2.imshow("my image",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


image = cv2.imread("C:\python question practice\image_pro.py\pic.png")

if image is not None:
    oky = cv2.imwrite("new_image.png",image)
    if oky:
        print("successfully saved...")
    else:
        print("not saved...")
else:
    print("image not found..")


image = cv2.imread("C:\python question practice\image_pro.py\pic.png")

h,w,c = image.shape
print("h:",h,"\nw:",w,"\nc:",c)


image = cv2.imread("C:\python question practice\image_pro.py\pic.png")


if image is not None:
    gray = cv2.cvtColor(image,cv2.COLOR_BGRA2GRAY)
    cv2.imshow("gray color",gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("image not found...!")



#what i learn in this class
# cv2.imread("file_location") # use for load image
# cv2.imwrite("output_image_set_name",image) # use for saved any image with name
# cv2.waitkey(0) #
# cv2.destroyAllWindows() 
# image.shape # (h,w,c)
# gray_image = cv2.cvtColor(image,cv2.COLOR_BGRA2GRAY) # use to convert any image itno gray color

image = cv2.imread("image_pro.py\pic.png") 

if image is not None:
    gray = cv2.cvtColor(image,cv2.COLOR_BGRA2GRAY)

    for_saved = cv2.imwrite("saved image",gray)
    if for_saved:
        print("image saved...")
    else:
        print("image not saved...!")
        
    cv2.imshow("gray image",gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("image not found...!")

        '''