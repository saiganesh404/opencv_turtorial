import cv2

capture = cv2.VideoCapture("resources/videos/dog.mp4")

while True:
    isTrue, frame = capture.read()
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Video", gray_frame)
    if cv2.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()
cv2.destoryAllWindows()
