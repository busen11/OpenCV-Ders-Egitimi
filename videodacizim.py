import cv2
import numpy as np

yakala = cv2.VideoCapture("cippi.mp4")

while yakala.isOpened():
    deger, kare = yakala.read()

    # Video bittiğinde veya kare okunamazsa döngüden çık
    if not deger:
        break

    kare = cv2.rectangle(kare, (89, 170), (116, 320), (0, 180, 93), 7) # Kare üzerine dikdörtgen çiz (x1, y1), (x2, y2), renk, kalınlık
    cv2.imshow("kare", kare)

    # 'q' tuşuna basılınca çık (30ms bekle)
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

# Kaynakları serbest bırak
yakala.release()
cv2.destroyAllWindows()