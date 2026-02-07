import cv2 as cv
vid=cv.VideoCapture(r'resources\video.mp4')

if(vid.isOpened()==False):
    print('Error opening video')

frame_width=int(vid.get(2))
frame_height=int(vid.get(3))

while(vid.isOpened()):
    ret , frame =vid.read()

    if ret == True:
        cv.imshow('Frame',frame)

        if cv.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break
vid.release()
cv.destroyAllWindows()
