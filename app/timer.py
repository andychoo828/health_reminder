# 核心计时器模块

from PyQt5.QtCore import QObject, QTimer, pyqtSignal

class Timer(QObject):
    """核心计时器类"""
    
    # 信号定义
    time_updated = pyqtSignal(int)  # 时间更新信号，发送剩余秒数
    time_up = pyqtSignal()  # 时间到信号
    status_changed = pyqtSignal(str)  # 状态变化信号，发送"running", "paused", "stopped"
    
    def __init__(self, settings):
        """初始化计时器
        
        Args:
            settings: 设置管理对象
        """
        super().__init__()
        self.settings = settings
        
        # 初始化计时器
        self.timer = QTimer()
        self.timer.setInterval(1000)  # 每秒触发一次
        self.timer.timeout.connect(self._on_timeout)
        
        # 计时器状态
        self.is_running = False
        self.is_paused = False
        
        # 获取时间间隔（秒）
        self.interval = self.settings.get_interval() * 60
        self.remaining_time = self.interval
    
    def _on_timeout(self):
        """每秒超时处理"""
        if self.remaining_time > 0:
            self.remaining_time -= 1
            self.time_updated.emit(self.remaining_time)
        else:
            # 时间到，触发提醒
            self.time_up.emit()
            # 暂停计时器，不自动开始下一轮
            self.pause()
    
    def start(self):
        """开始计时"""
        self.timer.start()
        self.is_running = True
        self.is_paused = False
        self.status_changed.emit("running")
    
    def pause(self):
        """暂停计时"""
        self.timer.stop()
        self.is_running = False
        self.is_paused = True
        self.status_changed.emit("paused")
    
    def stop(self):
        """停止计时"""
        self.timer.stop()
        self.is_running = False
        self.is_paused = False
        self.remaining_time = self.interval
        self.time_updated.emit(self.remaining_time)
        self.status_changed.emit("stopped")
    
    def reset(self):
        """重置计时"""
        self.remaining_time = self.interval
        self.time_updated.emit(self.remaining_time)
    
    def skip(self):
        """跳过当前周期"""
        self.time_up.emit()
        self.reset()
        self.start()
    
    def set_interval(self, minutes):
        """设置时间间隔（分钟）
        
        Args:
            minutes: 时间间隔（分钟）
        """
        self.interval = minutes * 60
        self.remaining_time = self.interval
        self.time_updated.emit(self.remaining_time)
        # 更新设置
        self.settings.set_interval(minutes)
        self.settings.save_settings()
    
    def get_remaining_time(self):
        """获取剩余时间（秒）
        
        Returns:
            剩余时间（秒）
        """
        return self.remaining_time
    
    def get_status(self):
        """获取当前状态
        
        Returns:
            当前状态："running", "paused", "stopped"
        """
        if self.is_running:
            return "running"
        elif self.is_paused:
            return "paused"
        else:
            return "stopped"
    
    def format_time(self, seconds):
        """格式化时间为 mm:ss 格式
        
        Args:
            seconds: 秒数
        
        Returns:
            格式化后的时间字符串
        """
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{minutes:02d}:{seconds:02d}"