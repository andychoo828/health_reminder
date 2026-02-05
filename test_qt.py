# 测试PyQt5应用是否能正常运行

import sys
import os
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtCore import Qt

class TestWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('测试窗口')
        self.setGeometry(100, 100, 300, 200)
        
        # 添加一个标签
        label = QLabel('PyQt5应用运行正常！', self)
        label.setAlignment(Qt.AlignCenter)
        label.setGeometry(50, 50, 200, 50)

if __name__ == '__main__':
    print('Starting test application...')
    app = QApplication(sys.argv)
    window = TestWindow()
    window.show()
    print('Window created, entering event loop...')
    sys.exit(app.exec_())