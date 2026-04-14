import cv2
from utils import get_limits
from PIL import Image

cube_colors = {
    "white":  [255, 255, 255],
    "yellow": [0, 255, 255],
    "blue":   [255, 0, 0],
    "green":  [0, 255, 0],
    "red":    [0, 0, 255],
    "orange": [0, 165, 255]
}



yellow = [0, 255, 255] # yellow in BGR
red = [0, 0, 255]
cam = cv2.VideoCapture(0);

while True:
  ret, frame = cam.read()
  
  hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
  
  mask = cv2.inRange(hsvImage, *get_limits(yellow))
  
  mask_ = Image.fromarray(mask)
  
  bbox = mask_.getbbox()
  
  # mask2 = cv2.inRange(hsvImage, *get_limits(red))
  
  # mask2_ = Image.fromarray(mask2)
  
  # bbox2 = mask2_.getbbox()
  
  # print(bbox2)
  if bbox is not None:
    x1, y1, x2, y2 = bbox
    # a1, b1, a2, b2 = bbox2
    cv2.rectangle(frame,(x1, y1), (x2, y2), (0, 255, 0), 5)
    # cv2.rectangle(frame,(a1, b1), (a2, b2), (0, 255, 0), 5)
    
  cv2.imshow('frame', frame)
  
  if cv2.waitKey(1) & 0xFF == ord('q'):
    break
  
cam.release()

cv2.destroyAllWindows()
