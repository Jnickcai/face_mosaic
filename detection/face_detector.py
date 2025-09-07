# detection/face_detector.py
import cv2
from utils.resource import resource_path
from config import CASCADE_PATH

class FaceDetector:
    def __init__(self):
        self.cascade = cv2.CascadeClassifier(resource_path(CASCADE_PATH))
        if self.cascade.empty():
            raise IOError(f"无法加载级联分类器：{resource_path(CASCADE_PATH)}")

    def detect(self, gray_frame):
        return self.cascade.detectMultiScale(
            gray_frame,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )