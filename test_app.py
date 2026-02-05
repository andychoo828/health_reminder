# 测试应用组件是否能正常工作

import sys
import os

# 处理PyInstaller单文件模式下的资源文件路径
if getattr(sys, 'frozen', False):
    # 运行在PyInstaller打包后的环境中
    app_path = sys._MEIPASS
else:
    # 运行在开发环境中
    app_path = os.path.dirname(os.path.abspath(__file__))

# 将应用路径添加到系统路径
sys.path.insert(0, app_path)

print(f"App path: {app_path}")
print("Testing components...")

# 测试1: 测试Settings组件
print("\n1. Testing Settings component...")
try:
    from app.settings import Settings
    settings = Settings()
    print(f"   Settings loaded successfully")
    print(f"   Interval: {settings.get_interval()} minutes")
    print(f"   Theme: {settings.get_theme()}")
    print(f"   Transparency: {settings.get_transparency()}")
    settings_test = True
except Exception as e:
    print(f"   Settings test failed: {e}")
    settings_test = False

# 测试2: 测试ActivitySuggestions组件
print("\n2. Testing ActivitySuggestions component...")
try:
    from app.activity_suggestions import ActivitySuggestions
    activity = ActivitySuggestions()
    suggestion = activity.get_random_suggestion()
    print(f"   ActivitySuggestions loaded successfully")
    print(f"   Random suggestion: {suggestion}")
    activity_test = True
except Exception as e:
    print(f"   ActivitySuggestions test failed: {e}")
    activity_test = False

# 测试3: 测试Timer组件
print("\n3. Testing Timer component...")
try:
    from app.timer import Timer
    if settings_test:
        timer = Timer(settings)
        print(f"   Timer loaded successfully")
        print(f"   Initial remaining time: {timer.get_remaining_time()} seconds")
        timer_test = True
    else:
        print(f"   Timer test skipped: Settings test failed")
        timer_test = False
except Exception as e:
    print(f"   Timer test failed: {e}")
    timer_test = False

# 测试4: 测试Reminder组件
print("\n4. Testing Reminder component...")
try:
    from app.reminder import Reminder
    if settings_test:
        reminder = Reminder(settings)
        print(f"   Reminder loaded successfully")
        print(f"   Sounds directory: {reminder.sounds_dir}")
        reminder_test = True
    else:
        print(f"   Reminder test skipped: Settings test failed")
        reminder_test = False
except Exception as e:
    print(f"   Reminder test failed: {e}")
    reminder_test = False

# 测试5: 测试PyQt5应用
print("\n5. Testing PyQt5 application...")
try:
    from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
    from PyQt5.QtCore import Qt
    
    app = QApplication(sys.argv)
    window = QMainWindow()
    window.setWindowTitle('测试窗口')
    window.setGeometry(100, 100, 300, 200)
    
    # 添加一个标签
    label = QLabel('PyQt5应用运行正常！', window)
    label.setAlignment(Qt.AlignCenter)
    label.setGeometry(50, 50, 200, 50)
    
    print(f"   PyQt5 application created successfully")
    pyqt_test = True
    
    # 不显示窗口，只是测试创建
    # window.show()
    # sys.exit(app.exec_())
except Exception as e:
    print(f"   PyQt5 application test failed: {e}")
    pyqt_test = False

# 测试6: 测试MainWindow组件
print("\n6. Testing MainWindow component...")
try:
    from app.main_window import MainWindow
    
    if pyqt_test:
        app = QApplication(sys.argv) if not QApplication.instance() else QApplication.instance()
        main_window = MainWindow()
        print(f"   MainWindow created successfully")
        print(f"   Window title: {main_window.windowTitle()}")
        main_window_test = True
        
        # 不显示窗口，只是测试创建
        # main_window.show()
        # sys.exit(app.exec_())
    else:
        print(f"   MainWindow test skipped: PyQt5 test failed")
        main_window_test = False
except Exception as e:
    print(f"   MainWindow test failed: {e}")
    import traceback
    traceback.print_exc()
    main_window_test = False

# 总结测试结果
print("\n--- Test Results ---")
print(f"Settings: {'✓' if settings_test else '✗'}")
print(f"ActivitySuggestions: {'✓' if activity_test else '✗'}")
print(f"Timer: {'✓' if timer_test else '✗'}")
print(f"Reminder: {'✓' if reminder_test else '✗'}")
print(f"PyQt5: {'✓' if pyqt_test else '✗'}")
print(f"MainWindow: {'✓' if main_window_test else '✗'}")

print("\nTest completed!")