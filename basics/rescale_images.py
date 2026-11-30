import cv2

def rescale_image(image, scale):
    height = int(image.shape[0] * scale)
    width = int(image.shape[1] * scale)
    
    return cv2.resize(image, (width, height), interpolation=cv2.INTER_AREA)

capture = cv2.VideoCapture("resources/videos/dog.mp4")

while True:
    isTrue, frame = capture.read()
    frame_resized = rescale_image(frame, 0.5)
    
    cv2.imshow("dog_rescaled", frame_resized)
    cv2.imshow("dog", frame)
    
    if cv2.waitKey(20) & 0xFF == ord('d'):
        break
    
capture.release()
cv2.destroyAllWindows()