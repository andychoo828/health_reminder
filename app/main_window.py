# 主窗口模块

import os
import sys
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QSpinBox, QGroupBox, QCheckBox, QSlider, 
    QGridLayout, QFrame, QSplitter, QComboBox, QFileDialog
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QPalette, QColor, QIcon

from .timer import Timer
from .reminder import Reminder
from .activity_suggestions import ActivitySuggestions
from .settings import Settings

class MainWindow(QMainWindow):
    """主窗口类"""
    
    def __init__(self):
        """初始化主窗口"""
        super().__init__()
        
        # 初始化设置
        self.settings = Settings()
        
        # 初始化活动建议
        self.activity_suggestions = ActivitySuggestions()
        
        # 初始化提醒机制
        self.reminder = Reminder(self.settings)
        
        # 初始化计时器
        self.timer = Timer(self.settings)
        
        # 系统托盘图标（由应用入口创建）
        self.tray_icon = None
        
        # 设置窗口标题
        self.setWindowTitle('久坐提醒')
        
        # 设置窗口图标
        self.setWindowIcon(self._load_icon())
        
        # 设置窗口大小
        self.setMinimumSize(400, 400)
        self.resize(450, 500)
        

        
        # 创建中心部件
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        # 创建布局
        self._create_layout()
        
        # 连接信号
        self._connect_signals()
        
        # 初始化界面
        self._update_ui()
    
    def _load_icon(self):
        """加载窗口图标（与系统托盘图标保持一致）"""
        # 获取应用路径
        if getattr(sys, 'frozen', False):
            # 运行在PyInstaller打包后的环境中
            base_path = sys._MEIPASS
        else:
            # 运行在开发环境中
            base_path = os.path.dirname(os.path.dirname(__file__))
        
        # 使用与系统托盘相同的图标
        icon_path = os.path.join(
            base_path, 
            'resources', 'icons', 'tray_icon.png'
        )
        if os.path.exists(icon_path):
            return QIcon(icon_path)
        else:
            # 如果图标文件不存在，返回默认图标
            return QIcon()
    
    def _create_layout(self):
        """创建主窗口布局"""
        # 主布局
        main_layout = QVBoxLayout(self.central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # 顶部：时间显示
        self.time_label = QLabel(self)
        font = QFont()
        font.setPointSize(48)
        font.setBold(True)
        self.time_label.setFont(font)
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("color: #2c3e50;")
        main_layout.addWidget(self.time_label)
        
        # 活动建议显示
        self.suggestion_label = QLabel(self)
        self.suggestion_label.setFont(QFont("Arial", 12))
        self.suggestion_label.setAlignment(Qt.AlignCenter)
        self.suggestion_label.setWordWrap(True)
        self.suggestion_label.setStyleSheet("color: #7f8c8d;")
        main_layout.addWidget(self.suggestion_label)
        
        # 分隔线
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setFrameShadow(QFrame.Sunken)
        main_layout.addWidget(separator)
        
        # 中部：时间设置和控制按钮
        control_layout = QVBoxLayout()
        
        # 时间间隔设置
        interval_group = QGroupBox("时间设置")
        interval_layout = QHBoxLayout()
        
        interval_layout.addWidget(QLabel("间隔时间: "))
        
        self.interval_spinbox = QSpinBox()
        self.interval_spinbox.setRange(1, 120)
        self.interval_spinbox.setValue(self.settings.get_interval())
        self.interval_spinbox.setSuffix(" 分钟")
        interval_layout.addWidget(self.interval_spinbox)
        
        # 添加快捷时间按钮
        interval_layout.addSpacing(10)
        quick_times = [5, 15, 30, 60]
        self.quick_time_buttons = []
        for time in quick_times:
            button = QPushButton(f"{time}分钟")
            button.setMinimumSize(70, 30)
            button.clicked.connect(lambda checked, t=time: self.interval_spinbox.setValue(t))
            interval_layout.addWidget(button)
            self.quick_time_buttons.append(button)
        
        interval_group.setLayout(interval_layout)
        control_layout.addWidget(interval_group)
        
        # 控制按钮（全部放在一行）
        button_layout = QHBoxLayout()
        button_layout.setSpacing(8)
        
        self.start_pause_button = QPushButton("开始")
        self.start_pause_button.setMinimumSize(90, 40)
        button_layout.addWidget(self.start_pause_button)
        
        self.reset_button = QPushButton("重置")
        self.reset_button.setMinimumSize(90, 40)
        button_layout.addWidget(self.reset_button)
        
        self.skip_button = QPushButton("跳过")
        self.skip_button.setMinimumSize(90, 40)
        button_layout.addWidget(self.skip_button)
        
        self.stop_sound_button = QPushButton("停止声音")
        self.stop_sound_button.setMinimumSize(90, 40)
        button_layout.addWidget(self.stop_sound_button)
        
        control_layout.addLayout(button_layout)
        
        main_layout.addLayout(control_layout)
        
        # 底部：提醒设置
        reminder_group = QGroupBox("提醒设置")
        reminder_layout = QGridLayout()
        
        # 第一行：三个选项
        self.notification_checkbox = QCheckBox("启用桌面通知")
        self.notification_checkbox.setChecked(self.settings.is_notification_enabled())
        reminder_layout.addWidget(self.notification_checkbox, 0, 0)
        
        self.tray_flash_checkbox = QCheckBox("启用托盘闪烁")
        self.tray_flash_checkbox.setChecked(self.settings.is_tray_flash_enabled())
        reminder_layout.addWidget(self.tray_flash_checkbox, 0, 1)
        
        self.suggestions_checkbox = QCheckBox("显示活动建议")
        self.suggestions_checkbox.setChecked(self.settings.is_suggestions_enabled())
        reminder_layout.addWidget(self.suggestions_checkbox, 0, 2)
        
        # 第二行：音效选项
        self.sound_checkbox = QCheckBox("启用音效")
        self.sound_checkbox.setChecked(self.settings.is_sound_enabled())
        reminder_layout.addWidget(self.sound_checkbox, 1, 0)
        
        self.sound_label = QLabel("音效选择：")
        reminder_layout.addWidget(self.sound_label, 1, 1)
        
        self.sound_button = QPushButton("选择音效文件")
        # 获取当前音效文件
        self._update_sound_button_text()
        reminder_layout.addWidget(self.sound_button, 1, 2)
        
        reminder_group.setLayout(reminder_layout)
        main_layout.addWidget(reminder_group)
        

    
    def _update_sound_button_text(self):
        """更新音效按钮文本"""
        current_sound = self.settings.get_sound_file()
        if current_sound and os.path.exists(current_sound):
            # 显示文件名
            self.sound_button.setText(os.path.basename(current_sound))
        else:
            self.sound_button.setText("选择音效文件")
    
    def _connect_signals(self):
        """连接信号和槽"""
        # 计时器信号
        self.timer.time_updated.connect(self._on_time_updated)
        self.timer.time_up.connect(self._on_time_up)
        self.timer.status_changed.connect(self._on_status_changed)
        
        # 按钮信号
        self.start_pause_button.clicked.connect(self._toggle_start_pause)
        self.reset_button.clicked.connect(self.reset_timer)
        self.skip_button.clicked.connect(self.skip_timer)
        self.stop_sound_button.clicked.connect(self._on_stop_sound)
        
        # 设置信号
        self.interval_spinbox.valueChanged.connect(self._on_interval_changed)
        self.notification_checkbox.stateChanged.connect(self._on_notification_changed)
        self.sound_checkbox.stateChanged.connect(self._on_sound_changed)
        self.tray_flash_checkbox.stateChanged.connect(self._on_tray_flash_changed)
        self.suggestions_checkbox.stateChanged.connect(self._on_suggestions_changed)
        self.sound_button.clicked.connect(self._on_sound_button_clicked)
    
    def _update_ui(self):
        """更新UI界面"""
        # 更新时间显示
        self._on_time_updated(self.timer.get_remaining_time())
        
        # 更新活动建议
        self._update_suggestion()
    
    def _on_time_updated(self, remaining_time):
        """处理时间更新
        
        Args:
            remaining_time: 剩余时间（秒）
        """
        # 更新时间显示
        time_str = self.timer.format_time(remaining_time)
        self.time_label.setText(time_str)
        
        # 更新托盘显示
        if self.tray_icon:
            self.tray_icon.update_timer_display(remaining_time)
    
    def _on_time_up(self):
        """处理时间到事件"""
        # 获取活动建议
        suggestion = None
        if self.settings.is_suggestions_enabled():
            suggestion = self.activity_suggestions.get_next_suggestion()
        
        # 触发提醒
        self.reminder.trigger_reminder(suggestion)
        
        # 更新活动建议显示
        if suggestion:
            self.suggestion_label.setText(f"建议: {suggestion}")
    
    def _on_status_changed(self, status):
        """处理状态变化
        
        Args:
            status: 新状态（"running", "paused", "stopped"）
        """
        # 更新开始/暂停按钮文本
        if status == "running":
            self.start_pause_button.setText("暂停")
            if self.tray_icon:
                self.tray_icon.update_start_pause_text(True)
        else:
            self.start_pause_button.setText("开始")
            if self.tray_icon:
                self.tray_icon.update_start_pause_text(False)
    
    def _toggle_start_pause(self):
        """切换开始/暂停状态"""
        if self.timer.is_running:
            self.pause_timer()
        else:
            self.start_timer()
    
    def start_timer(self):
        """开始计时"""
        self.timer.start()
    
    def pause_timer(self):
        """暂停计时"""
        self.timer.pause()
    
    def reset_timer(self):
        """重置计时"""
        self.timer.reset()
        # 更新活动建议
        self._update_suggestion()
        # 停止托盘图标闪烁
        if self.tray_icon:
            self.tray_icon.stop_blinking()
    
    def skip_timer(self):
        """跳过当前周期"""
        self.timer.skip()
    
    def _update_suggestion(self):
        """更新活动建议显示"""
        if self.settings.is_suggestions_enabled():
            suggestion = self.activity_suggestions.get_random_suggestion()
            self.suggestion_label.setText(f"建议: {suggestion}")
        else:
            self.suggestion_label.setText("")
    
    def _on_interval_changed(self, value):
        """处理时间间隔变化
        
        Args:
            value: 新的时间间隔（分钟）
        """
        self.timer.set_interval(value)
    
    def _on_notification_changed(self, state):
        """处理通知设置变化
        
        Args:
            state: 复选框状态
        """
        enable = (state == Qt.Checked)
        self.settings.set_notification_enabled(enable)
        self.settings.save_settings()
    
    def _on_sound_changed(self, state):
        """处理音效设置变化
        
        Args:
            state: 复选框状态
        """
        enable = (state == Qt.Checked)
        self.settings.set_sound_enabled(enable)
        self.settings.save_settings()
    
    def _on_sound_button_clicked(self):
        """处理音效文件选择按钮点击事件"""
        # 获取当前音效文件路径
        current_sound = self.settings.get_sound_file()
        
        # 打开文件选择对话框
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "选择音效文件",
            os.path.dirname(current_sound) if current_sound else "",
            "音频文件 (*.mp3 *.wav *.ogg *.flac)"
        )
        
        if file_path:
            # 更新设置
            self.settings.set_sound_file(file_path)
            self.settings.save_settings()
            # 更新按钮文本
            self._update_sound_button_text()
    
    def _on_stop_sound(self):
        """处理停止声音按钮点击事件"""
        self.reminder.stop_sound()
    
    def _on_tray_flash_changed(self, state):
        """处理托盘闪烁设置变化
        
        Args:
            state: 复选框状态
        """
        enable = (state == Qt.Checked)
        self.settings.set_tray_flash_enabled(enable)
        self.settings.save_settings()
    
    def _on_suggestions_changed(self, state):
        """处理活动建议设置变化
        
        Args:
            state: 复选框状态
        """
        enable = (state == Qt.Checked)
        self.settings.set_suggestions_enabled(enable)
        self.settings.save_settings()
        self._update_suggestion()
    
    
    def set_tray_icon(self, tray_icon):
        """设置系统托盘图标
        
        Args:
            tray_icon: 系统托盘图标对象
        """
        self.tray_icon = tray_icon
        self.reminder.set_tray_icon(tray_icon)
    

    
    def closeEvent(self, event):
        """处理窗口关闭事件"""
        # 如果系统托盘图标存在，隐藏主窗口而不退出
        if self.tray_icon:
            self.hide()
            event.ignore()
        else:
            # 退出应用
            event.accept()