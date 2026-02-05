# 系统托盘模块

import os
import sys
from PyQt5.QtWidgets import QSystemTrayIcon, QMenu, QAction
from PyQt5.QtGui import QIcon, QPixmap
from PyQt5.QtCore import Qt, QTimer

class TrayIcon(QSystemTrayIcon):
    """系统托盘图标类"""
    
    def __init__(self, main_window, settings, parent=None):
        """初始化系统托盘图标
        
        Args:
            main_window: 主窗口对象
            settings: 设置管理对象
            parent: 父对象
        """
        super().__init__(parent)
        self.main_window = main_window
        self.settings = settings
        
        # 获取应用路径
        if getattr(sys, 'frozen', False):
            # 运行在PyInstaller打包后的环境中
            base_path = sys._MEIPASS
        else:
            # 运行在开发环境中
            base_path = os.path.dirname(os.path.dirname(__file__))
        
        # 图标文件路径
        self.icons_dir = os.path.join(
            base_path, 
            'resources', 'icons'
        )
        
        # 加载图标
        self.normal_icon = self._load_icon('tray_icon.png')
        self.active_icon = self._load_icon('tray_icon_active.png')
        
        # 设置默认图标
        self.setIcon(self.normal_icon)
        
        # 创建菜单
        self._create_menu()
        
        # 连接信号
        self.activated.connect(self._on_activated)
        
        # 设置提示信息
        self.setToolTip('久坐提醒')
        
        # 初始化闪烁定时器
        self.blink_timer = QTimer(self)
        self.blink_timer.setInterval(500)  # 500ms间隔闪烁
        self.blink_timer.timeout.connect(self._toggle_blink)
        self.is_blinking = False
        self.current_blink_icon = 0  # 0: normal, 1: active
    
    def _load_icon(self, icon_name):
        """加载图标
        
        Args:
            icon_name: 图标文件名
        
        Returns:
            QIcon: 加载的图标
        """
        icon_path = os.path.join(self.icons_dir, icon_name)
        # 如果图标文件不存在，使用默认图标
        if os.path.exists(icon_path):
            return QIcon(icon_path)
        else:
            # 创建一个简单的默认图标
            pixmap = QPixmap(32, 32)
            pixmap.fill(Qt.green if icon_name == 'tray_icon.png' else Qt.red)
            return QIcon(pixmap)
    
    def _toggle_blink(self):
        """切换闪烁图标"""
        if self.current_blink_icon == 0:
            self.setIcon(self.active_icon)
            self.current_blink_icon = 1
        else:
            self.setIcon(self.normal_icon)
            self.current_blink_icon = 0
    
    def start_blinking(self):
        """开始闪烁"""
        if not self.is_blinking and self.settings.is_tray_flash_enabled():
            self.blink_timer.start()
            self.is_blinking = True
    
    def stop_blinking(self):
        """停止闪烁并恢复默认图标"""
        self.blink_timer.stop()
        self.setIcon(self.normal_icon)
        self.is_blinking = False
        self.current_blink_icon = 0
    
    def _create_menu(self):
        """创建托盘菜单"""
        menu = QMenu()
        
        # 显示主窗口
        self.show_window_action = QAction('显示主窗口', self)
        self.show_window_action.triggered.connect(self._show_main_window)
        menu.addAction(self.show_window_action)
        
        # 开始/暂停
        self.start_pause_action = QAction('开始', self)
        self.start_pause_action.triggered.connect(self._toggle_start_pause)
        menu.addAction(self.start_pause_action)
        
        # 重置
        self.reset_action = QAction('重置', self)
        self.reset_action.triggered.connect(self._reset_timer)
        menu.addAction(self.reset_action)
        
        # 跳过
        self.skip_action = QAction('跳过', self)
        self.skip_action.triggered.connect(self._skip_timer)
        menu.addAction(self.skip_action)
        
        # 分隔线
        menu.addSeparator()
        
        # 退出
        self.quit_action = QAction('退出', self)
        self.quit_action.triggered.connect(self._quit_app)
        menu.addAction(self.quit_action)
        
        # 设置菜单
        self.setContextMenu(menu)
    
    def _on_activated(self, reason):
        """处理托盘图标激活事件
        
        Args:
            reason: 激活原因
        """
        # 左键点击显示主窗口
        if reason == QSystemTrayIcon.Trigger:
            self._show_main_window()
        # 双击也显示主窗口
        elif reason == QSystemTrayIcon.DoubleClick:
            self._show_main_window()
    
    def _show_main_window(self):
        """显示主窗口"""
        self.main_window.show()
        self.main_window.raise_()
        self.main_window.activateWindow()
    
    def _toggle_start_pause(self):
        """切换开始/暂停状态"""
        if hasattr(self.main_window, 'timer'):
            if self.main_window.timer.is_running:
                self.main_window.pause_timer()
                self.start_pause_action.setText('开始')
            else:
                self.main_window.start_timer()
                self.start_pause_action.setText('暂停')
    
    def _reset_timer(self):
        """重置计时器"""
        if hasattr(self.main_window, 'timer'):
            self.main_window.reset_timer()
    
    def _skip_timer(self):
        """跳过当前周期"""
        if hasattr(self.main_window, 'timer'):
            self.main_window.skip_timer()
    
    def _quit_app(self):
        """退出应用"""
        # 隐藏托盘图标
        self.hide()
        # 退出应用
        if hasattr(self.main_window, 'close'):
            self.main_window.close()
    
    def update_timer_display(self, remaining_time):
        """更新托盘提示信息显示剩余时间
        
        Args:
            remaining_time: 剩余时间（秒）
        """
        minutes = remaining_time // 60
        seconds = remaining_time % 60
        tooltip = f'久坐提醒 - {minutes:02d}:{seconds:02d}'
        self.setToolTip(tooltip)
    
    def update_start_pause_text(self, is_running):
        """更新开始/暂停菜单项文本
        
        Args:
            is_running: 是否正在运行
        """
        self.start_pause_action.setText('暂停' if is_running else '开始')
    
    def show_reminder_message(self, title, message):
        """显示托盘消息
        
        Args:
            title: 消息标题
            message: 消息内容
        """
        self.showMessage(title, message, QSystemTrayIcon.Information, 5000)