import cv2 as cv
import numpy as np


img=cv.imread('resources\car-image.jpg')
print (f"shape of image is {img.shape}")

# (360, 614, 3)

resize = cv.resize(img,(300,200))

imgC=img[0:200,200:500]






cv.imshow('Original',img)
cv.imshow('Resized',resize)
cv.imshow('cropes',imgC)

cv.waitKey(0)
cv.destroyAllWindows()