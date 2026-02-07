import cv2 as cv
import numpy as np

def empty(a):
    pass

cv.namedWindow('trackbarwindow')
cv.resizeWindow('trackbarwindow',640,240)
path = 'resources\car-image.jpg'

# 12 72 51 255 56 251

# 16 52 10 255 37 245

# img=cv.imread(path)
# imgHs=cv.cvtColor(img,cv.COLOR_BGR2HSV)

# cv.createTrackbar('hue Min','trackbarwindow',0,179,empty)
# cv.createTrackbar('hue Max','trackbarwindow',179,179,empty)
# cv.createTrackbar('Sat Min','trackbarwindow',0,255,empty)
# cv.createTrackbar('Sat Max','trackbarwindow',255,255,empty)
# cv.createTrackbar('val Min','trackbarwindow',0,255,empty)
# cv.createTrackbar('val Max','trackbarwindow',255,255,empty)


cv.createTrackbar('hue Min','trackbarwindow',16,179,empty)
cv.createTrackbar('hue Max','trackbarwindow',52,179,empty)
cv.createTrackbar('Sat Min','trackbarwindow',10,255,empty)
cv.createTrackbar('Sat Max','trackbarwindow',255,255,empty)
cv.createTrackbar('val Min','trackbarwindow',37,255,empty)
cv.createTrackbar('val Max','trackbarwindow',245,255,empty)



while True:
    img=cv.imread(path)
    imgHs=cv.cvtColor(img,cv.COLOR_BGR2HSV)

    h_min=cv.getTrackbarPos('hue Min','trackbarwindow')
    h_max=cv.getTrackbarPos('hue Max','trackbarwindow')
    s_min=cv.getTrackbarPos('Sat Min','trackbarwindow')
    s_max=cv.getTrackbarPos('Sat Max','trackbarwindow')
    v_min=cv.getTrackbarPos('val Min','trackbarwindow')
    v_max=cv.getTrackbarPos('val Max','trackbarwindow')

    print(h_min,h_max,s_min,s_max,v_min,v_max)

    lower=np.array([h_min,s_min,v_min])
    upper=np.array([h_max,s_max,v_max])
    
    mask=cv.inRange(imgHs,lower,upper)

    imgResult=cv.bitwise_and(img,img,mask=mask)


    cv.imshow('Original',img)   
    cv.imshow('HSV',imgHs)
    cv.imshow('Mask',mask)
    cv.imshow('Result',imgResult)

    cv.waitKey(1)
cv.destroyAllWindows()