# 提醒机制模块

import os
import sys
import pygame
from plyer import notification

class Reminder:
    """提醒机制类"""
    
    def __init__(self, settings, tray_icon=None):
        """初始化提醒机制
        
        Args:
            settings: 设置管理对象
            tray_icon: 系统托盘图标对象（可选）
        """
        self.settings = settings
        self.tray_icon = tray_icon
        
        # 初始化pygame混音器
        pygame.mixer.init()
        
        # 获取应用路径
        if getattr(sys, 'frozen', False):
            # 运行在PyInstaller打包后的环境中
            base_path = sys._MEIPASS
        else:
            # 运行在开发环境中
            base_path = os.path.dirname(os.path.dirname(__file__))
        
        # 音效文件目录
        self.sounds_dir = os.path.join(
            base_path, 
            'resources', 'sounds'
        )
    
    def set_tray_icon(self, tray_icon):
        """设置系统托盘图标对象
        
        Args:
            tray_icon: 系统托盘图标对象
        """
        self.tray_icon = tray_icon
    
    def show_notification(self, title, message):
        """显示桌面通知
        
        Args:
            title: 通知标题
            message: 通知内容
        """
        if self.settings.is_notification_enabled():
            try:
                notification.notify(
                    title=title,
                    message=message,
                    app_name='久坐提醒',
                    timeout=5  # 通知显示5秒
                )
            except Exception as e:
                print(f"显示通知失败: {e}")
    
    def play_sound(self):
        """播放提醒音效（不循环）"""
        if self.settings.is_sound_enabled():
            try:
                # 获取音效文件路径
                sound_file = self.settings.get_sound_file()
                sound_path = os.path.join(self.sounds_dir, sound_file)
                
                # 检查音效文件是否存在
                if os.path.exists(sound_path):
                    # 先停止当前播放的音效
                    self.stop_sound()
                    # 加载并播放音效（play(0) 表示只播放一次）
                    pygame.mixer.music.load(sound_path)
                    pygame.mixer.music.play(0)
                else:
                    # 尝试使用绝对路径加载default.mp3
                    default_sound_path = os.path.join(self.sounds_dir, 'default.mp3')
                    if os.path.exists(default_sound_path):
                        self.stop_sound()
                        pygame.mixer.music.load(default_sound_path)
                        pygame.mixer.music.play(0)
                    else:
                        print(f"音效文件不存在: {sound_path}")
                        print(f"默认音效文件路径: {default_sound_path}")
            except Exception as e:
                print(f"播放音效失败: {e}")
    
    def trigger_reminder(self, activity_suggestion=None):
        """触发完整提醒
        
        Args:
            activity_suggestion: 活动建议（可选）
        """
        # 构建提醒消息
        title = "该活动一下了！"
        if activity_suggestion:
            message = f"时间到了，{activity_suggestion}"
        else:
            message = "时间到了，起来活动一下吧！"
        
        # 执行各种提醒方式
        self.show_notification(title, message)
        self.play_sound()
        
        # 开始托盘图标闪烁
        if self.tray_icon:
            self.tray_icon.start_blinking()
    
    def stop_sound(self):
        """停止播放音效"""
        try:
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.stop()
        except Exception as e:
            print(f"停止音效失败: {e}")
    
    def __del__(self):
        """清理资源"""
        self.stop_sound()
        pygame.mixer.quit()