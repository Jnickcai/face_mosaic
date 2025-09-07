一个小程序，从视频读取或者摄像头读取图像，通过opencv识别人脸，并马赛克化

文件结构如下：
face_mosaic/
│
├── main.py                   # 主程序入口，启动 GUI
├── gui/                      # GUI 相关界面逻辑
│   ├── __init__.py
│   └── app.py
│
├── video/                    # 视频处理核心逻辑
│   ├── __init__.py
│   ├── video_source.py       # 视频源选择（文件/摄像头）
│   └── processor.py          # 视频帧处理（人脸检测 + 马赛克）
│
├── detection/                # 检测模型相关
│   ├── __init__.py
│   └── face_detector.py      # Haar Cascade 封装
│
├── utils/                    # 工具函数
│   ├── __init__.py
│   └── resource.py           # 资源路径兼容 PyInstaller
│
├── config.py                 # 配置常量（如马赛克强度、模型路径等）
│
└── assets/                   # 资源文件（haarcascade_frontalface_default.xml）