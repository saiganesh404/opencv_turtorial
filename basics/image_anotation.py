import cv2
import numpy as np

blank = np.zeros((500,  500, 3), dtype = "uint8")

#blank_rectangle = cv2.rectangle(blank, (0, 0), (blank.shape[1]//2, blank.shape[0]//2), (0, 255, 255), -1)

#cv2.circle(blank, (blank.shape[1]//2, blank.shape[0]//2), 200, (0, 255, 255), -1)
#cv2.line(blank, (0, 0), (blank.shape[1]//2, blank.shape[0]//2), (0, 255, 0), 4)
cv2.putText(blank, "Hello World", (250, 250), cv2.FONT_HERSHEY_TRIPLEX, 1, (255, 255, 255))
cv2.imshow("blank image", blank)
cv2.waitKey(0)
cv2.destroyAllWindows()