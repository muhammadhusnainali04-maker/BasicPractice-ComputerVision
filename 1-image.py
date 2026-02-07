import cv2 as cv
import numpy as np
karnel=np.ones((5,5),np.uint8)
img=cv.imread('resources\husnain .jpg')

# # viewing image
# img=cv.resize(img,(200,200))
# cv.imshow('Husnain',img)
# cv.waitKey(0)

# # grey image
# gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
# cv.imshow('Gray',gray)
# cv.waitKey(0)

# # making black and white
# (thresh,binary)=cv.threshold(gray,127,255,cv.THRESH_BINARY)
# cv.imshow('Gray',binary)
# cv.waitKey(0)


# # blurring image
# blurr=cv.GaussianBlur(img,(7,7),0)
# cv.imshow('Blur',blurr)
# cv.waitKey(0)

# making edges
edges=cv.Canny(img,100,200)
cv.imshow('Edges',edges)
cv.waitKey(0)

# thockness of line 
dilated=cv.dilate(edges,(7,7),iterations=1) 
cv.imshow('dilated',dilated)
cv.waitKey(0)

dilated2=cv.dilate(edges,karnel,iterations=1) 
cv.imshow('dilated2',dilated2)
cv.waitKey(0)
# imwrite('husnain_grey.jgp',grey)



