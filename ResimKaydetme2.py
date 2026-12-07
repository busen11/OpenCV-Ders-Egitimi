import cv2
import numpy as np

resim = cv2.imread("alfa.png")
cv2.imshow("opencv",resim)
b = cv2.waitKey(0)
if b == ord('!'):
    cv2.destroyAllWindows()
elif b == ord('3'):
    cv2.imwrite("alfa3.jpg", resim)