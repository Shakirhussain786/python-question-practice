# simple open cv practice project
import cv2

class shap_project:

    def __init__(self,image):

        self.image = image
                
    def rectangle_shape(self):

        print("\n")

        x = int(input("Enter first x - axis value:"))
        y = int(input("Enter first y - axis value:"))

        x1 = int(input("Enter second x - axis value:"))
        y1 = int(input("Enter second y - axis value:"))

        check_color = int(input("\n1.blue\n2.yellow\n3.red\nchoose color:"))

        if check_color <0 or check_color > 3:
            print("out of range...!")
        elif check_color == 1:
            color = (255,0,0)
        elif check_color == 2:
            color = (0,255,0)
        elif check_color == 3:
            color = (0,0,255)
        else:
            color = (0,255,0)

        thickness = int(int(input("Enter thickness value:")))

        point_1 = (x,y)
        point_2 = (x1,y1)
        #color = check_color

        img_read = cv2.imread(self.image)

        for_rectangle = cv2.rectangle(img_read , point_1 , point_2 , color , thickness)

        print("----options----")
        print("1.show")
        print("2.save")

        choice = int(input("What do you want to do?:"))
        if choice < 0 or choice > 2 :
            print("invalid choice...!")
        elif choice == 1:
            cv2.imshow("ractangle shape ",for_rectangle)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        elif choice == 2:
            for_saved = cv2.imwrite("ractangle_shape.png",img_read)
            if for_saved:
                print("imag esaved successfully...")
            else:
                print("somthing wrong with this image...!")
        else:
            print("something is wrong...!")
    def circle_shape(self):
        print("\n")
        x = int(input("Enter x value:"))
        y = int(input("Enter y value:"))
        r = int(input("Enter radius size of circle:"))
        check_color = int(input("\n1.blue\n2.yellow\n3.red\nchoose color:"))
        
        if check_color <0 or check_color > 3:
            print("out of range...!")
        elif check_color == 1:
            color = (255,0,0)
        elif check_color == 2:
            color = (0,255,0)
        elif check_color == 3:
            color = (0,0,255)
        else:
            color = (0,255,0)

        thickness = int(input("Enter thickness value:"))
        center = (x,y)
        radius = r
        img_read = cv2.imread(self.image)

        for_circle = cv2.circle(img_read,center,radius,color,thickness)
        print("----options----")
        print("1.show")
        print("2.save")

        choice = int(input("What do you want to do?:"))
        if choice < 0 or choice > 2 :
            print("invalid choice...!")
        elif choice == 1:
            cv2.imshow("circle shape ",for_circle)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        elif choice == 2:
            for_saved = cv2.imwrite("circle_shape.png",img_read)
            if for_saved:
                print("imag esaved successfully...")
            else:
                print("somthing wrong with this image...!")
        else:
            print("something is wrong...!")

    def simple_line(self):
        print("\n")
        x = int(input("Enter starting x point value:"))
        y = int(input("Enter starting y point value:"))
        x1 = int(input("Enter ending x point value:"))
        y1 = int(input("Enter ending y point value:"))

        check_color = int(input("\n1.blue\n2.yellow\n3.red\nchoose color:"))

        if check_color <0 or check_color > 3:
            print("out of range...!")
        elif check_color == 1:
            color = (255,0,0)
        elif check_color == 2:
            color = (0,255,0)
        elif check_color == 3:
            color = (0,0,255)
        else:
            color = (0,255,0)

        thickness = int(input("Enter thickness value:"))

        point_1 = (x,y)
        point_2 = (x1,y1)

        img_read_l = cv2.imread(self.image)

        for_line = cv2.line(img_read_l,point_1,point_2,color,thickness)

        print("----options----")
        print("1.show")
        print("2.save")

        choice = int(input("What do you want to do?:"))
        if choice < 0 or choice > 2 :
            print("invalid choice...!")
        elif choice == 1:
            cv2.imshow("line shape ",for_line)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        elif choice == 2:
            for_saved = cv2.imwrite("line_shape.png",img_read_l)
            if for_saved:
                print("imag esaved successfully...")
            else:
                print("somthing wrong with this image...!")
        else:
            print("something is wrong...!")

    def main_window(self):
        while True:
            print("\n")
            print("---First OpenCV Project---")
            print("1.Rectangle shape creation")
            print("2.Circle shape creation")
            print("3.Simple line shape creation")

            option = int(input("Choose any option:"))
            try:
                if option == 1:
                    self.rectangle_shape()
                elif option == 2:
                    self.circle_shape()
                elif option == 3:
                    self.simple_line()
                else:
                    print("invalid choice...!")
            except Exception as e:
                print("invalid type error...!")
                
main_image = input("Enter image path:").lower()

if main_image:
    print("image loaded...")
else:
    print("somthing wrng with image path..!")
    
if __name__ == "__main__":
    shape = shap_project(main_image)
    shape.main_window()

        