# 配置管理模块

import os
import sys
import configparser
from pathlib import Path

class Settings:
    """配置管理类"""
    
    def __init__(self):
        # 处理PyInstaller单文件模式下的资源文件路径
        if getattr(sys, 'frozen', False):
            # 运行在PyInstaller打包后的环境中
            self.base_path = sys._MEIPASS
        else:
            # 运行在开发环境中
            self.base_path = os.path.dirname(os.path.dirname(__file__))
        
        # 获取应用数据目录
        self.app_data_dir = self._get_app_data_dir()
        # 确保应用数据目录存在
        os.makedirs(self.app_data_dir, exist_ok=True)
        
        # 配置文件路径
        self.default_config_path = os.path.join(
            self.base_path, 
            'config', 'default_config.ini'
        )
        self.user_config_path = os.path.join(self.app_data_dir, 'user_config.ini')
        
        # 配置解析器
        self.config = configparser.ConfigParser()
        
        # 加载配置
        self.load_settings()
    
    def _get_app_data_dir(self):
        """获取应用数据目录"""
        if os.name == 'nt':  # Windows
            return os.path.join(os.environ['APPDATA'], 'SedentaryReminder')
        elif os.name == 'posix':  # macOS and Linux
            return os.path.join(os.path.expanduser('~'), '.sedentaryreminder')
        else:
            return os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config')
    
    def load_settings(self):
        """加载配置"""
        # 首先加载默认配置
        self.config.read(self.default_config_path)
        
        # 然后加载用户配置（如果存在），覆盖默认配置
        if os.path.exists(self.user_config_path):
            self.config.read(self.user_config_path)
    
    def save_settings(self):
        """保存配置到用户配置文件"""
        with open(self.user_config_path, 'w') as configfile:
            self.config.write(configfile)
    
    def get_setting(self, section, key, default=None, value_type=str):
        """获取配置项
        
        Args:
            section: 配置节
            key: 配置项键
            default: 默认值
            value_type: 配置值类型
        
        Returns:
            转换后的配置值
        """
        try:
            if value_type == bool:
                return self.config.getboolean(section, key)
            elif value_type == int:
                return self.config.getint(section, key)
            elif value_type == float:
                return self.config.getfloat(section, key)
            else:
                return self.config.get(section, key)
        except (configparser.NoSectionError, configparser.NoOptionError):
            return default
    
    def set_setting(self, section, key, value):
        """设置配置项
        
        Args:
            section: 配置节
            key: 配置项键
            value: 配置值
        """
        if not self.config.has_section(section):
            self.config.add_section(section)
        self.config.set(section, key, str(value))
    
    def reset_to_default(self):
        """重置为默认配置"""
        # 重新加载默认配置
        self.config = configparser.ConfigParser()
        self.config.read(self.default_config_path)
        # 保存到用户配置文件
        self.save_settings()
    
    def get_interval(self):
        """获取时间间隔（分钟）"""
        return self.get_setting('General', 'interval', 30, int)
    
    def set_interval(self, interval):
        """设置时间间隔（分钟）"""
        self.set_setting('General', 'interval', interval)
    
    def is_startup_with_system(self):
        """获取是否开机自启"""
        return self.get_setting('General', 'startup_with_system', False, bool)
    
    def set_startup_with_system(self, enable):
        """设置是否开机自启"""
        self.set_setting('General', 'startup_with_system', enable)
    
    def get_theme(self):
        """获取主题"""
        return self.get_setting('General', 'theme', 'light', str)
    
    def set_theme(self, theme):
        """设置主题"""
        self.set_setting('General', 'theme', theme)
    

    
    def is_notification_enabled(self):
        """获取是否启用通知"""
        return self.get_setting('Reminder', 'enable_notification', True, bool)
    
    def set_notification_enabled(self, enable):
        """设置是否启用通知"""
        self.set_setting('Reminder', 'enable_notification', enable)
    
    def is_sound_enabled(self):
        """获取是否启用音效"""
        return self.get_setting('Reminder', 'enable_sound', True, bool)
    
    def set_sound_enabled(self, enable):
        """设置是否启用音效"""
        self.set_setting('Reminder', 'enable_sound', enable)
    
    def get_sound_file(self):
        """获取音效文件"""
        return self.get_setting('Reminder', 'sound_file', 'default.mp3', str)
    
    def set_sound_file(self, sound_file):
        """设置音效文件"""
        self.set_setting('Reminder', 'sound_file', sound_file)
    
    def is_tray_flash_enabled(self):
        """获取是否启用托盘闪烁"""
        return self.get_setting('Reminder', 'enable_tray_flash', True, bool)
    
    def set_tray_flash_enabled(self, enable):
        """设置是否启用托盘闪烁"""
        self.set_setting('Reminder', 'enable_tray_flash', enable)
    
    def is_suggestions_enabled(self):
        """获取是否启用活动建议"""
        return self.get_setting('Activity', 'enable_suggestions', True, bool)
    
    def set_suggestions_enabled(self, enable):
        """设置是否启用活动建议"""
        self.set_setting('Activity', 'enable_suggestions', enable)