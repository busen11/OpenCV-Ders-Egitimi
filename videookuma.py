import cv2
import numpy as np

yakala = cv2.VideoCapture("cippi.mp4")

while (yakala.isOpened()):
    deger, kare = yakala.read()

    gray = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)

    cv2.imshow("BEN", gray)
    a = cv2.waitKey(30) #bunu 0 yaparsak kare kare oynatıyor videoyu
    if a == ord('q'):
        break

yakala.release()
cv2.destroyAllWindows()

