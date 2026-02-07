import cv2 as cv
import numpy as np

path1 ='resources\haarcascade_frontalface_default.xml'
path='resources\husnain .jpg'

faceCascade=cv.CascadeClassifier(path1)
img=cv.imread(path)
imgGray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
faces=faceCascade.detectMultiScale(imgGray,1.1,4)

for (x,y,w,h) in faces:
    cv.rectangle(img,(x,y),(x+w,y+w),(255,0,0),2)


cv.imshow('Original',img)
cv.waitKey(0)
cv.destroyAllWindows()
