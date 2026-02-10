import cv2
import numpy as np

# 创建一个带有四个通道的透明背景图像（RGBA）
height, width = 480, 640
image = np.zeros((height, width, 4), dtype=np.uint8)
image[:, :, 3] = 0  # 设置透明度通道为0，即完全透明

# 定义椭圆参数（中心坐标、长轴、短轴、旋转角度、开始角度、结束角度、颜色、填充）
ellipse_color = (255, 0, 0, 100)  # 红色，带有透明度
ellipse_thickness = 3  # 填充椭圆

# 计算九宫格的格子大小
cell_width = width // 3
cell_height = height // 3

# 绘制九个椭圆
for row in range(3):
    for col in range(3):
        center_coordinates = ((col + 0.5) * cell_width, (row + 0.5) * cell_height)
        axes_length = (cell_width // 3, cell_height // 3)  # 椭圆短轴取格子宽高的1/3
        cv2.ellipse(image, tuple(map(int, center_coordinates)), tuple(map(int, axes_length)), 0, 0, 360, ellipse_color, ellipse_thickness)

# 保存图像
cv2.imwrite('img.png', image)