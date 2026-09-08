#OpenCV class 3
#video processing 
import cv2
'''
import cv2

capture = cv2.VideoCapture(0)

while True:
    ret,frame = capture.read()
    if not ret:
        print("could not read frames")
        break

    cv2.imshow("vedio capture",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("quiting...")
        break

capture.release()
cv2.destroyAllWindows()


#santax cv2.VideWriter(filname , codec , fps ,frame_size)
#codec : mean kis format mai ham save karingy apne fames ko
#fps : kitna smooth hoga 
# frame_size = image ko kis (width and height )

camera = cv2.VideoCapture(0) # zero mean will use our on laptop camera 1/2 for external

frame_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))

codec = cv2.VideoWriter_fourcc(*"XVID")
recoder = cv2.VideoWriter("my_video.avi",codec ,20, (frame_width,frame_height))

while True:
    success,image = camera.read()

    if not success:
        break

    recoder.write(image)
    cv2.imshow("recording live",image)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
recoder.release()
cv2.destroyAllWindows()



camera = cv2.VideoCapture(0)

frame_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))

codec = cv2.VideoWriter_fourcc(*"XVID")
recorder = cv2.VideoWriter("my_video.avi",codec,90,(frame_width,frame_height))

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

'''


