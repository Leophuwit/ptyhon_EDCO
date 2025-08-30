import cv2 

img = cv2.imread("python couse 2\week03\Yamal.png")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

new_width = 200
new_height = 180

resized_image = cv2.resize(img, (new_width, new_height))

# cv2.imshow("")
cv2.imshow("Result of image",resized_image)

cv2.waitKey()
cv2.destroyAllWindows(