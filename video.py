import cv2
import numpy as np

yakala = cv2.VideoCapture(0)

while True:
    deger, kare = yakala.read()
    cv2.imshow("BEN",kare)
    a = cv2.waitKey(1) #1 diyince video sonsuz devam ediyor,0 olunca her hareketten sonra devam ediyor video
    if a == ord('q'):
        break

yakala.release()
cv2.destroyAllWindows()