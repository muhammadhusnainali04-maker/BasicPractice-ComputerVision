import cv2 as cv
cap=cv.VideoCapture(0)

if(cap.isOpened()==False):
    print('Error opening video')


def hd():
    cap.set(3,1280) # fixing width
    cap.set(4,720) # fixing height  
def FullHD():
    cap.set(3,1920) # fixing width
    cap.set(4,1080) # fixing height
def VGA():
    cap.set(3,640) # fixing width
    cap.set(4,480) # fixing height




while(cap.isOpened()):
    ret , frame =cap.read()

    if ret == True:
        cv.imshow('Frame',frame)

        if cv.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break
cap.release()
cv.destroyAllWindows()