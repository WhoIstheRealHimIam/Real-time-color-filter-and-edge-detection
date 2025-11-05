import cv2
import numpy as np
def apply_filter(image,filter_type):
    FI=image.copy()
    if filter_type=="original":
     return image
    elif filter_type=="red_tint":
       FI[:,:,1] = 0
       FI[:,:,0] = 0
    elif filter_type=="blue_tint":
       FI[:,:,0] = 0
       FI[:,:,2] = 0
    elif filter_type=="green_tint":
       FI[:,:,1] = 0
       FI[:,:,2] = 0
    elif filter_type=="sobel":
       GI = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
       sobelx = cv2.Sobel(GI, cv2.CV_64F, 1, 0, ksize=3)
       sobely = cv2.Sobel(GI, cv2.CV_64F, 0, 1, ksize=3)
       CS = cv2.bitwise_or(sobelx.astype('uint8'), sobely.astype('uint8'))
       FI = cv2.cvtColor(CS, cv2.COLOR_GRAY2BGR)
    elif filter_type=="canny":
       GI = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
       edges = cv2.Canny(GI, 100,200)
       FI = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    return FI


image_path='example.jpg'
image=cv2.imread(image_path)

if image is None:
   print("Error: couldnt load image")
else:
   filter_type="original"

   print("Press following keys to apply the following:")
   print("r - red tint")
   print("b - blue tint")
   print("g - green tint")
   print("s - Sobel Edge Detection")
   print("c - Canny edge detectionf")
   print("q - quit")

   while True:
      FI= apply_filter(image, filter_type)
      cv2.imshow("Filtered image:", FI)
      key=cv2.waitKey(0) & 0xFF
      if key == ord("r"):
         filter_type="red_tint"
      elif key == ord("g"):
         filter_type="green_tint"
      elif key == ord("b"):
         filter_type="blue_tint"
      elif key == ord("s"):
         filter_type="sobel"
      elif key == ord("c"):
         filter_type="canny"
      elif key == ord("q"):
         print("Exiting...")
         break
      else:
         print("Invalid key , try using : r,g,b,s,c,q")

   cv2.destroyAllWindows()
      
    
         
         

    
    

      