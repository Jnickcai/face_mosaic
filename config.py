# config.py
MOSAIC_SIZE = 20

#根据选择不同的分类器
# CASCADE_PATH = r'assets\haarcascade_profileface.xml'
# CASCADE_PATH = r'assets\haarcascade_frontalcatface.xml'     
# CASCADE_PATH = r'assets\haarcascade_frontalcatface_extended.xml'
CASCADE_PATH = r'assets\haarcascade_frontalface_alt.xml'    
# CASCADE_PATH = r'assets\haarcascade_frontalface_alt2.xml'   
# CASCADE_PATH = r'assets\haarcascade_frontalface_alt_tree.xml'
# CASCADE_PATH = r'assets\haarcascade_frontalface_default.xml'
  
  
WINDOW_NAME = r'Face Mosaic'
DEFAULT_WINDOW_SIZE = (800, 600)
DETECT_INTERVAL = 5  # 每 N 帧检测一次
FPS_UPDATE_INTERVAL = 10  # 每 N 帧更新一次 FPS