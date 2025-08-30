#import คือการเรียกใช้งานตัว library หรือ Module ตัว OpenCV โดยใช้ชื่อว่า cv2
import cv2

#print(cv2.__version__)
#The named of library [cv2] /.The named of a funtion()
# .imread() ใช้ในการอ่านรูปภาพ\ . imread() Used to read an images
img =cv2.imread ('week01/meme.png')

#,imwrite ()Used to new an images
# Include 2 argumeny (1.named of new file ['new.png ], 2.image)
cv2.imwrite('new.png',img)

#.imshow() Show an images
cv2.imshow('show an image',img)

# .waitKey (0) Press any button for ....
# .destroyAllWindows() Close a Windows.()
cv2.waitKey(0)
cv2.destroyAllWindows()
