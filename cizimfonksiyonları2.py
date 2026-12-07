import cv2
import numpy as np



resim = cv2.imread("alfavtol2.png")
cv2.imshow("havalivtol", resim)
cv2.waitKey(0)
cv2.destroyAllWindows()

dikdortgen = cv2.rectangle(resim,(0,0),(793,793),(0,0,255),11)
cv2.imshow("havali", dikdortgen)
cv2.waitKey(0)
cv2.destroyAllWindows()

daire = cv2.circle(resim,(400,400),40,(0,0,255),11)
cizgicizme = cv2.line(resim,(360,400),(440,400),(0,0,255),10)
cizgicizme2 = cv2.line(resim,(400,360),(400,440),(0,0,255),10)
cv2.imshow("havaliamadaireli",daire)
cv2.waitKey(0)
cv2.destroyAllWindows()
