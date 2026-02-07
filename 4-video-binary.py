import cv2 as cv
vid=cv.VideoCapture(r'resources\video.mp4')

while True:
    (ret, frame )=vid.read()
    gray=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
    (thresh,binary)=cv.threshold(gray,127,255,cv.THRESH_BINARY)
    
    if ret ==True:
        cv.imshow('Frame',binary)

        if cv.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break
vid.release()
cv.destroyAllWindows()