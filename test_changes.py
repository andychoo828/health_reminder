#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
测试脚本：验证健康提醒应用的改进
1. 任务栏图标与系统盘图标保持一致
2. 计时结束后暂停计时
3. 计时结束后声音可以手动停止，不循环播放
"""

import os
import sys
import time
import subprocess
import psutil

# 获取脚本所在目录
script_dir = os.path.dirname(os.path.abspath(__file__))


def kill_existing_instances():
    """杀死已存在的应用实例"""
    print("正在检查并杀死已存在的应用实例...")
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            cmdline = ' '.join(proc.info['cmdline'])
            if '健康提醒' in cmdline or 'health_reminder' in cmdline.lower():
                print(f"杀死进程: {proc.info['pid']} - {proc.info['name']}")
                proc.kill()
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass


def run_app():
    """运行应用"""
    print("正在启动健康提醒应用...")
    app_path = os.path.join(script_dir, 'main.py')
    
    # 使用pythonw.exe运行，避免打开控制台窗口
    pythonw_path = sys.executable.replace('python.exe', 'pythonw.exe')
    
    process = subprocess.Popen([pythonw_path, app_path], 
                               cwd=script_dir,
                               stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE,
                               text=True)
    
    return process


def test_changes():
    """测试各项改进"""
    print("=" * 50)
    print("健康提醒应用改进测试")
    print("=" * 50)
    
    # 1. 杀死已存在的实例
    kill_existing_instances()
    
    # 2. 运行应用
    process = run_app()
    
    # 3. 等待应用启动
    time.sleep(2)
    
    # 4. 检查进程是否正在运行
    if process.poll() is not None:
        print("应用启动失败！")
        stdout, stderr = process.communicate()
        print(f"错误信息: {stderr}")
        return False
    
    print("应用启动成功！")
    print("\n测试说明：")
    print("1. 检查任务栏图标是否与系统托盘图标一致")
    print("2. 检查计时结束后是否暂停（可将时间设短一些测试）")
    print("3. 检查声音是否只播放一次，且可通过'停止声音'按钮手动停止")
    print("\n按 Enter 键退出测试...")
    
    # 等待用户输入
    input()
    
    # 5. 关闭应用
    print("正在关闭应用...")
    process.terminate()
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        process.kill()
    
    print("测试完成！")
    return True


if __name__ == "__main__":
    test_changes()