import sys
from PySide6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

app = QApplication(sys.argv)

window = QWidget()
layout = QVBoxLayout(window)

# 创建 QLabel 显示图像
label = QLabel()
pixmap = QPixmap('ellipse_transparent.png')
label.setPixmap(pixmap)
label.setAlignment(Qt.AlignCenter)

# 根据图像大小调整 QLabel 的大小
label.setFixedSize(pixmap.size())

layout.addWidget(label)
window.setLayout(layout)
window.show()

sys.exit(app.exec())