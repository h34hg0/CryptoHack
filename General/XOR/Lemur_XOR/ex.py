import cv2

lemur = cv2.imread('lemur.png')
flag = cv2.imread('flag.png')

result = cv2.bitwise_xor(lemur, flag)

cv2.imwrite('flag_img.png', result)