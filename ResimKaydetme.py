import cv2
import numpy as np

resim = cv2.imread("alfa.png",1) #  1 renkli, 0 gri, -1 alfa kanalıyla
cv2.imshow("alfarenkli",resim)
gray = cv2.cvtColor(resim, cv2.COLOR_BGR2GRAY)
cv2.imshow("alfagri",gray)
cv2.imwrite("grialfa.png",gray)
cv2.waitKey(0)
cv2.destroyAllWindows()