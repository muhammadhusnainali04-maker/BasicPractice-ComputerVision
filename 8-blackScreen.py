import cv2 as cv
import numpy as np

# create a 3-channel (BGR) image with uint8 type
img = np.zeros((550, 550, 3),np.uint8)

# fill with a BGR color (blue here)
img[:] = 215, 0, 0

cv.line(img,(0,0),( 400,450),(0,255,0),3)
# 0,0 is the starting point of the line
# 400,450 is the ending point of the line
# 0,255,0 is the color of the line (green here)
# 3 is the thickness of the line

cv.line(img,(0,0),(img.shape[0],img.shape[1]),(0,55,0),3)

cv.rectangle(img,(90,80),( 200,250),(0,0,255),3)

cv.circle(img,(200,220),30,(255,255,0),3)

cv.imshow('Black Screen', img)

cv.waitKey(0)
cv.destroyAllWindows()
