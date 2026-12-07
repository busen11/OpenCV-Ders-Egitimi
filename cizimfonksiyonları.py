import cv2
import numpy as np

resim = np.zeros((512,512,3),np.uint8) #512x512 boyutlarında siyah bir resim oluşturur
cv2.imshow("Siyahekran",resim)

cizgicizme = cv2.line(resim,(0,0),(256,256),(216,96,255),3) #resim,başlangıç noktası,bitiş noktası,renk,kalınlık
cizgicizme2 = cv2.line(resim,(512,0),(000,226),(216,96,255),3)
cv2.imshow("cizgiliekran",cizgicizme)
cv2.imshow("cizgiliekran",cizgicizme2)
cv2.waitKey(0)
cv2.destroyAllWindows()

daire = cv2.circle(resim,(400,400),40,(0,0,255),11) #resim,merkez koordinatları,yarıçap,renk,kalınlık
cv2.imshow("daireekran",daire)
cv2.waitKey(0)
cv2.destroyAllWindows()

dikdortgen = cv2.rectangle(resim,(100,100),(200,200),(0,255,0),5) #resim,sol üst köşe koordinatları,sağ alt köşe koordinatları,renk,kalınlık
cv2.imshow("dikdortgenekran",dikdortgen)
cv2.waitKey(0)
cv2.destroyAllWindows()
