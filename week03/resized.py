import cv2

img = cv2.imread('python couse 2/week03/Yamal.png')

height, width = img.shape[:2]

print(f"Standard of size an image : {width}x{height}")

cv2.imshow("Result",img)

cv2.waitKey(0)
cv2.destroyAllWindows()