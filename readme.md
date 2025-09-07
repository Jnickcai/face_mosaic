
### 项目介绍
一个小程序，从视频读取或者摄像头读取图像，通过opencv识别人脸，并马赛克化

### 项目部署
1. 安装miniconda
2. 运行  conda env create -f environment.yml -n face_mosaic
3. 运行  conda activate face_mosaic
4. 运行  python main.py

### 项目结构
````text
face_mosaic/
├── main.py                    # 主程序入口，启动 GUI
├── gui/
│   ├── __init__.py
│   └── app.py                 # GUI 界面逻辑
├── video/
│   ├── __init__.py
│   ├── video_source.py        # 视频源选择（文件/摄像头）
│   └── processor.py           # 视频帧处理（人脸检测 + 马赛克）
├── detection/
│   ├── __init__.py
│   └── face_detector.py       # Haar Cascade 封装
├── utils/
│   ├── __init__.py
│   └── resource.py            # 资源路径兼容 PyInstaller
├── config.py                 # 配置常量（如马赛克强度、模型路径等）
└── assets/                   # 资源文件
    └── haarcascade_frontalface_default.xml
````


### 应用截图：
<img src="image.png" alt="图片1" width="400" />

<img src="image-3.png" alt="图片2" width="400" />

