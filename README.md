# 健康提醒计时工具

一个简单易用的久坐提醒工具，帮助用户定时起身活动，保持健康的工作习惯。

## 功能特点

- ⏰ **可自定义时间间隔**：默认30分钟，支持1-120分钟任意设置
- 📣 **多种提醒方式**：桌面通知、音效提醒、托盘闪烁
- 💡 **活动建议**：每次提醒显示随机活动建议
- 📱 **系统托盘支持**：后台运行，不影响工作
- 🎨 **个性化设置**：支持窗口透明度调节、主题切换
- ⚙️ **开机自启**：支持开机自动运行
- 🌐 **跨平台**：支持Windows、macOS、Linux

## 技术栈

- **核心语言**：Python 3.8+
- **GUI框架**：PyQt5
- **通知库**：plyer
- **音效库**：pygame

## 安装和运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行应用

```bash
python main.py
```

## 使用说明

1. **启动应用**：运行main.py文件，应用将在系统托盘中显示
2. **显示主窗口**：点击系统托盘图标或右键菜单选择"显示主窗口"
3. **设置时间间隔**：在主窗口中调整"间隔时间"滑块
4. **开始计时**：点击"开始"按钮启动计时器
5. **控制计时**：使用"暂停"、"重置"、"跳过"按钮控制计时
6. **个性化设置**：在"提醒设置"中调整提醒方式和其他选项

## 项目结构

```
health_reminder/
├── main.py                 # 应用入口文件
├── app/                    # 核心功能模块
│   ├── main_window.py     # 主窗口类
│   ├── timer.py           # 核心计时器模块
│   ├── reminder.py        # 提醒机制模块
│   ├── settings.py        # 设置管理模块
│   ├── tray_icon.py       # 系统托盘功能
│   └── activity_suggestions.py  # 活动建议模块
├── resources/              # 资源文件
│   ├── icons/             # 图标资源
│   └── sounds/            # 音效资源
├── config/                # 配置文件
│   └── default_config.ini # 默认配置文件
├── requirements.txt       # 依赖声明
└── README.md              # 项目说明文档
```

## 自定义设置

### 修改活动建议

在`app/activity_suggestions.py`文件中，可以修改或添加新的活动建议。

### 更换音效

将自定义音效文件放入`resources/sounds/`目录，并在设置中选择相应的音效文件。

### 更换图标

将自定义图标文件放入`resources/icons/`目录，支持.ico和.png格式。

## 开发和贡献

欢迎提交Issue和Pull Request来帮助改进这个项目！

### 开发环境搭建

1. 克隆项目仓库
2. 安装依赖：`pip install -r requirements.txt`
3. 运行应用：`python main.py`

## 许可证

MIT License

## 作者

健康提醒工具开发团队

## 联系方式

如有问题或建议，欢迎通过GitHub Issues反馈。

---

保持健康，定期活动！💪