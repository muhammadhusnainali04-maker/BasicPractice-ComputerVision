import cv2 as cv
import numpy as np


frameWidth=320
frameHeight=240
cap=cv.VideoCapture(0)
cap.set(3,frameWidth)
cap.set(4,frameHeight)
cap.set(10,130)


def empty(a):
    pass



cv.namedWindow('HSV')
cv.resizeWindow('HSV',640,240)

cv.createTrackbar('hue Min','HSV',0,179,empty)
cv.createTrackbar('hue Max','HSV',179,179,empty)
cv.createTrackbar('Sat Min','HSV',0,255,empty)
cv.createTrackbar('Sat Max','HSV',255,255,empty)
cv.createTrackbar('val Min','HSV',0,255,empty)
cv.createTrackbar('val Max','HSV',255,255,empty)



while True:
    _, img =cap.read()
    img = cv.flip(img, 1)
    imgHs=cv.cvtColor(img,cv.COLOR_BGR2HSV)

    h_min=cv.getTrackbarPos('hue Min','HSV')
    h_max=cv.getTrackbarPos('hue Max','HSV')
    s_min=cv.getTrackbarPos('Sat Min','HSV')
    s_max=cv.getTrackbarPos('Sat Max','HSV')
    v_min=cv.getTrackbarPos('val Min','HSV')
    v_max=cv.getTrackbarPos('val Max','HSV')

    print(h_min,h_max,s_min,s_max,v_min,v_max)

    lower=np.array([h_min,s_min,v_min])
    upper=np.array([h_max,s_max,v_max])

    mask=cv.inRange(imgHs,lower,upper)

    imgResult=cv.bitwise_and(img,img,mask=mask)

    mask=cv.cvtColor(mask,cv.COLOR_GRAY2BGR)
    hStack=np.hstack((img,mask,imgResult))

    

    cv.imshow('Result',hStack)
    if cv.waitKey(1) & 0xFF==ord('q'):
         break

cap.release()
cv.destroyAllWindows()


# 35 144 102 204 51 204
# 0 75 40 209 168 234
# 70 179 74 198 143 233