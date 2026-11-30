import cv2

#converting images into cv2 images by using 
#cv2.imshow(image_path)
cat = cv2.imread("resources/Photos/cat.jpg")
cat_large = cv2.imread("resources/Photos/cat_large.jpg")
cats = cv2.imread("resources/Photos/cats.jpg")
cats_2 = cv2.imread("resources/Photos/cats 2.jpg")
group_1 = cv2.imread("resources/Photos/group 1.jpg")

#cv2.imshow(window_name, image_path)
cv2.imshow("Cat Image", group_1)

#This part is for not letting the image window getting killed.
cv2.waitKey(0)
cv2.destroyAllWindows()