# video/processor.py
import cv2
import time
from config import *
from detection.face_detector import FaceDetector

class VideoProcessor:
    def __init__(self):
        self.detector = FaceDetector()
        self.cached_faces = []
        self.frame_count = 1

    def apply_mosaic(self, frame, faces):
        """
        对图像中检测到的人脸区域应用马赛克效果
        
        参数:
            frame: numpy数组,表示输入的图像帧
            faces: 列表，包含检测到的人脸坐标信息，每个元素为(x, y, w, h)元组
                    x, y为人脸矩形框左上角坐标,w为宽度,h为高度
        
        返回值:
            numpy数组.处理后的图像帧,人脸区域已被马赛克处理并添加绿色边框
        """
        # 遍历所有检测到的人脸区域，逐个应用马赛克效果
        for (x, y, w, h) in faces:
            # --- 安全检查开始 ---
            if w <= 0 or h <= 0:
                print(f"⚠️ 无效人脸尺寸: w={w}, h={h}")
                continue

            # 确保坐标不越界
            x = max(0, x)
            y = max(0, y)
            x_end = min(frame.shape[1], x + w)
            y_end = min(frame.shape[0], y + h)

            if x >= x_end or y >= y_end:
                print(f"⚠️ 人脸坐标越界: ({x},{y},{w},{h})")
                continue

            face_roi = frame[y:y_end, x:x_end]
            
            if face_roi.size == 0:
                print(f"⚠️ face_roi 为空: shape={face_roi.shape}")
                continue
        # --- 安全检查结束 ---
            # 提取人脸区域
            face_roi = frame[y:y+h, x:x+w]
            # 将人脸区域缩小到马赛克块大小
            small = cv2.resize(face_roi, (MOSAIC_SIZE, MOSAIC_SIZE), interpolation=cv2.INTER_LINEAR)
            # 将缩小后的图像放大回原尺寸，形成马赛克效果
            mosaic = cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)
            # 将马赛克图像替换原图像中的人脸区域
            frame[y:y+h, x:x+w] = mosaic
            # 在马赛克区域周围绘制绿色矩形边框
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        return frame

    def process(self, video_source):
        cap = cv2.VideoCapture(video_source)
        if not cap.isOpened():
            print("❌ 无法打开视频源！")
            return False

        cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(WINDOW_NAME, *DEFAULT_WINDOW_SIZE)

        fps_counter = 0
        start_time = time.time()
        current_fps = 0

        while True:
            ret, frame = cap.read()
            if not ret:
                print("视频流结束或无法读取。")
                break

            # FPS 计算
            fps_counter += 1
            if fps_counter >= FPS_UPDATE_INTERVAL:
                current_fps = fps_counter / (time.time() - start_time)
                start_time = time.time()
                fps_counter = 0

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            # 定期间隔检测人脸
            if self.frame_count % DETECT_INTERVAL == 0:
                faces = self.detector.detect(gray)
                self.cached_faces = faces
                self.frame_count = 1
            else:
                faces = self.cached_faces
                self.frame_count += 1

            # 应用马赛克
            frame = self.apply_mosaic(frame, faces)

            # 显示 FPS
            cv2.putText(frame, f"FPS: {current_fps:.1f}",
                        (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            cv2.imshow(WINDOW_NAME, frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == 27:
                break
            if cv2.getWindowProperty(WINDOW_NAME, cv2.WND_PROP_VISIBLE) < 1:
                break

        cap.release()
        cv2.destroyAllWindows()
        return True