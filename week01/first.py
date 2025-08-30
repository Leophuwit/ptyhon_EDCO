# import คือการเรียกใช้งานตัว Library or Module ตัว OpenCV โดยใช้ชื่อว่า cv2
#cv2 = OpenCV
import cv2

#  used to show the version of OpenCV
print(cv2.__version__)
# The named of library[cv2] \ . the named of a funtion()
# .imread() ใช้ในการอ่านรูปภาพ \ .imread() Used to read an images
img = cv2.imread("python couse 2\meme lebron.jpg")

# .imwrite()Used to new an images
# Include 2 argument(1.the named of new file ["new.png"], 2.image)
cv2.imwrite("new.png",img)

# .imshow() = show an image
cv2.imshow("show an image",img)

# .waitKey() Press any button to ...
# .destroyAllWindows() Close a Windows()
cv2.waitKey()
cv2.destroyAllWindows()
