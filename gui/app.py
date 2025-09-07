# gui/app.py
import tkinter as tk
from tkinter import messagebox
from video.video_source import select_video_file
from video.processor import VideoProcessor

class VideoApp:
    def __init__(self, root):
        self.root = root
        self.processor = VideoProcessor()
        self.setup_ui()

    def setup_ui(self):
        self.root.title("人脸检测 - 视频源选择")
        self.root.geometry("400x200")
        self.root.resizable(False, False)

        tk.Label(self.root, text="请选择视频源：", font=("微软雅黑", 14)).pack(pady=20)

        tk.Button(self.root, text="📁 选择本地视频",
                  font=("微软雅黑", 12), width=20,
                  command=self.on_video_file).pack(pady=10)

        tk.Button(self.root, text="📷 使用摄像头",
                  font=("微软雅黑", 12), width=20,
                  command=self.on_camera).pack(pady=10)

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def on_video_file(self):
        path = select_video_file()
        if path:
            self.root.withdraw()  # 隐藏 GUI
            success = self.processor.process(path) #调用视频处理
            self.root.deiconify()  # 恢复 GUI
            if not success:
                messagebox.showerror("错误", "无法打开视频文件。")

    def on_camera(self):
        self.root.withdraw()
        success = self.processor.process(0) #调用摄像头处理器
        self.root.deiconify()
        if not success:
            messagebox.showerror("错误", "无法打开摄像头。")

    def on_close(self):
        self.root.quit()
        self.root.destroy()