import cv2

#converting images into cv2 images by using imshow(image_path)
cat = cv2.imread("resources/Photos/cat.jpg")
cat_large = cv2.imread("resources/Photos/cat_large.jpg")
cats = cv2.imread("resources/Photos/cats.jpg")

#cv2.imshow(window_name, image_path)
cv2.imshow("Cat Image", cats)

#This part is for not letting the image window getting killed.
cv2.waitKey(0)
cv2.destroyAllWindows()