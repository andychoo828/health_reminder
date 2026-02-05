# 应用入口文件

import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt, QCoreApplication

# 处理PyInstaller单文件模式下的资源文件路径
if getattr(sys, 'frozen', False):
    # 运行在PyInstaller打包后的环境中
    app_path = sys._MEIPASS
else:
    # 运行在开发环境中
    app_path = os.path.dirname(os.path.abspath(__file__))

# 将应用路径添加到系统路径
sys.path.insert(0, app_path)

from app.main_window import MainWindow
from app.tray_icon import TrayIcon

def main():
    """应用主函数"""
    # 确保只有一个应用实例
    QCoreApplication.setAttribute(Qt.AA_EnableHighDpiScaling)  # 支持高DPI
    QCoreApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)  # 使用高DPI图标
    
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)  # 主窗口关闭时不退出应用
    
    # 创建主窗口
    main_window = MainWindow()
    
    # 创建系统托盘图标
    tray_icon = TrayIcon(main_window, main_window.settings)
    
    # 将托盘图标设置给主窗口
    main_window.set_tray_icon(tray_icon)
    
    # 显示托盘图标
    tray_icon.show()
    
    # 启动后显示主窗口
    main_window.show()
    
    # 确保窗口可见
    main_window.raise_()
    main_window.activateWindow()
    
    # 运行应用
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()