# 创建简单的闹钟图标

from PIL import Image, ImageDraw

# 创建一个32x32的图像
img = Image.new('RGBA', (32, 32), (255, 255, 255, 0))  # 透明背景

draw = ImageDraw.Draw(img)

# 绘制闹钟外圆
outer_circle = (4, 4, 28, 28)
draw.ellipse(outer_circle, outline=(0, 128, 255), width=3)

# 绘制闹钟内圆
inner_circle = (8, 8, 24, 24)
draw.ellipse(inner_circle, fill=(255, 255, 255), outline=(0, 128, 255), width=2)

# 绘制时针
hour_hand = [(16, 16), (16, 10)]
draw.line(hour_hand, fill=(0, 0, 0), width=3)

# 绘制分针
minute_hand = [(16, 16), (22, 20)]
draw.line(minute_hand, fill=(0, 0, 0), width=2)

# 绘制闹钟铃铛
bell1 = [(10, 6), (13, 2), (19, 2), (22, 6)]
draw.polygon(bell1, fill=(0, 128, 255))

import os

# 保存图标
tray_icon_path = 'd:\\python\\health_reminder\\resources\\icons\\tray_icon.png'
img.save(tray_icon_path, 'PNG')

# 创建活跃状态的图标
img_active = Image.new('RGBA', (32, 32), (255, 255, 255, 0))
draw_active = ImageDraw.Draw(img_active)

# 绘制活跃状态的闹钟外圆
outer_circle_active = (4, 4, 28, 28)
draw_active.ellipse(outer_circle_active, outline=(255, 0, 0), width=3)

# 绘制活跃状态的闹钟内圆
inner_circle_active = (8, 8, 24, 24)
draw_active.ellipse(inner_circle_active, fill=(255, 255, 255), outline=(255, 0, 0), width=2)

# 绘制活跃状态的时针
hour_hand_active = [(16, 16), (16, 10)]
draw_active.line(hour_hand_active, fill=(0, 0, 0), width=3)

# 绘制活跃状态的分针
minute_hand_active = [(16, 16), (22, 20)]
draw_active.line(minute_hand_active, fill=(0, 0, 0), width=2)

# 绘制活跃状态的闹钟铃铛
bell1_active = [(10, 6), (13, 2), (19, 2), (22, 6)]
draw_active.polygon(bell1_active, fill=(255, 0, 0))

# 保存活跃状态图标
tray_icon_active_path = 'd:\\python\\health_reminder\\resources\\icons\\tray_icon_active.png'
img_active.save(tray_icon_active_path, 'PNG')

print("图标创建完成！")