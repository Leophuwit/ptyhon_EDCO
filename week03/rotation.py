import cv2
import numpy as np
import matplotlib.pyplot as plt

print(np.__version__)

img = cv2.imread ("python couse 2/week03/Yamal.png")

degree = [15,45,90,180]
rotation_image = []

center = (width // 2, height // 2)


# for loops use to knowc about circle round of data

for x in degree:
    rotation_matrix = cv2.getRotationMatrix2D(Center, degree, 1.0)
    # rotayion
    rotated  = cv2.warpAffine(img, rotation_matrix,(200,200))
    # rotation
    rotated_images.append (rotated)
    
plt.imshow(img)
plt.title("result")
plt.axis(off)
cv2.imshow ("Rotation",img)

cv2.waitKey()
cv2.destroyAllWindows()