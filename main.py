# main.py
import tkinter as tk
from gui.app import VideoApp

if __name__ == "__main__":
    root = tk.Tk()
    app = VideoApp(root)
    root.mainloop()