#import cv2 คือ การเรียก cv2
import cv2

#print(cv2.__version__)

#capคือ VideoCapture(ชื่่อ file ของวีดีโอ)
cap = cv2.VideoCapture('python couse 2/Week02/f1cat.mp4')

# .ret=return
# ท่าไม่retจะbreqak

while True:
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imshow('Videoplayback',frame)
    if cv2.waitKey(30) & 0xFF ==ord('q'):
        break
 
 #คือการเรียกการใช้งานของวีดีโอ
 #คือการหยุดการทำงาน  
cap.release()
cv2.destroyAllWindows()