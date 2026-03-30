import matplotlib.pyplot as plt
import numpy as np

# 创建图形和坐标轴
fig, ax = plt.subplots(figsize=(6, 6))

# 定义圆的参数
center = (0, 0)  # 圆心坐标
radius = 1       # 半径

# 创建圆
circle = plt.Circle(center, radius, color='blue', fill=False, linewidth=2)

# 添加圆到坐标轴
ax.add_patch(circle)

# 设置坐标轴范围
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)

# 设置等比例坐标轴，确保圆看起来是圆的
ax.set_aspect('equal')

# 添加网格
ax.grid(True, alpha=0.3)

# 添加标题和标签
plt.title('圆形图示', fontsize=14)
plt.xlabel('X轴')
plt.ylabel('Y轴')

# 显示图形
plt.show()
