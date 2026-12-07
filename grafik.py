import cv2
import numpy as np
import matplotlib.pyplot as plt  # type: ignore

img = cv2.imread("alfa.png",0)
plt.imshow(img,cmap="gray",interpolation="bicubic")
plt.xticks([])
plt.yticks([])
plt.show()
