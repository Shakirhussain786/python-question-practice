# simple open cv practice project
import cv2
import time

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
            print("4.record video")

            option = int(input("Choose any option:"))
            try:
                if option == 1:
                    self.rectangle_shape()
                elif option == 2:
                    self.circle_shape()
                elif option == 3:
                    self.simple_line()
                elif option == 4:
                    self.video_rec()
                else:
                    print("invalid choice...!")
            except Exception as e:
                print("invalid type error...!")

    def video_rec(self):

        file = input("enter name for save video:").lower()
        file_name = file + ".avi"

        if ".avi" in file:
            main_name = file
        else:
            main_name = file_name

        for_fps = int(input("Enter fps value:"))

        camera = cv2.VideoCapture(0)
        frame_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
        frame_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))

        print("\n Note: press (q) for stop recoding...")
        print("video will start in next 5 sec...")
        time.sleep(5)

        codec = cv2.VideoWriter_fourcc(*"XVID")
        recorder = cv2.VideoWriter(main_name,codec,for_fps,(frame_width,frame_height))

        #title = input("enter a title name for recoding:").lower()

        while True:

            success , image = camera.read()

            if not success:
                break
            recorder.write(image)
            cv2.imshow("live recording",image)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        camera.release()
        recorder.release()
        cv2.destroyAllWindows()
        print("video savid....")

                
main_image = input("\nEnter image path:").lower()

if main_image:
    print("image loaded...")
else:
    print("somthing wrng with image path..!")
    
if __name__ == "__main__":
    shape = shap_project(main_image)
    shape.main_window()

        