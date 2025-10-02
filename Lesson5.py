import cv2
import numpy as np
img = cv2.imread("opencv-assets-main\pika.png")
# img1 = cv2.line(img, (209,0), (418,400), (20,76,74), 2)
#img1 = cv2.circle(img, (209,207), 50, (218, 97, 226), -4)
#img1 = cv2.rectangle(img, (150, 200), (250, 300), (20, 76, 74), -10)
#img1 = cv2.putText(img, "HELLOOOOO", (150,200), cv2.FONT_HERSHEY_DUPLEX, 1, (218,97,226), 5)
#img1 = cv2.ellipse(img, (120, 220), (100,250), 40, 0, 360, (218, 97, 226), -4 )
pts = np.array([[150, 250], [170, 250], [65, 100]], np.int32 )
pts = pts.reshape((-1,1,2))
img1 = cv2.polylines(img, [pts], True, (232, 25, 121), 4)
cv2.imshow("screen" ,img1)
cv2.waitKey(0)