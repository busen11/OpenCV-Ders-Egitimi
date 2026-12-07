import cv2
import numpy as np

resim = cv2.imread("alfavtol.png")
cv2.imshow("havaliii", resim)
cv2.waitKey(0)
cv2.destroyAllWindows()

yaziyazma = cv2.putText(resim,"SALAKBERAT",(500,111),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),3)
cv2.imshow("havliii",yaziyazma)
cv2.waitKey(0)
cv2.destroyAllWindows()