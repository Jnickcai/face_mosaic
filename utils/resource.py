# utils/resource.py
import os
import sys

def resource_path(relative_path):
    """ 获取资源的正确路径，兼容 PyInstaller 打包 """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(base_path, relative_path)