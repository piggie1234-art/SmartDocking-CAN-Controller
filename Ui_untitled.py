# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'untitled.ui'
##
## Created by: Qt User Interface Compiler version 6.6.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QLabel,
    QLineEdit, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QSlider, QStatusBar, QTabWidget,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1280, 720)
        font = QFont()
        font.setPointSize(18)
        MainWindow.setFont(font)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setEnabled(True)
        font1 = QFont()
        font1.setPointSize(10)
        self.tabWidget.setFont(font1)
        self.tabWidget.setTabBarAutoHide(False)
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.tab.setFont(font)
        self.label_camera1 = QLabel(self.tab)
        self.label_camera1.setObjectName(u"label_camera1")
        self.label_camera1.setGeometry(QRect(550, 520, 211, 21))
        self.label_camera1.setFont(font1)
        self.pushButton_chooseseat1 = QPushButton(self.tab)
        self.pushButton_chooseseat1.setObjectName(u"pushButton_chooseseat1")
        self.pushButton_chooseseat1.setGeometry(QRect(100, 500, 131, 21))
        self.pushButton_chooseseat1.setFont(font1)
        self.pushButton_chooseseat1.setStyleSheet(u"button.setStyleSheet(\"text-align: left;\")")
        self.label_video1 = QLabel(self.tab)
        self.label_video1.setObjectName(u"label_video1")
        self.label_video1.setGeometry(QRect(50, 50, 640, 360))
        font2 = QFont()
        font2.setPointSize(20)
        self.label_video1.setFont(font2)
        self.label_position1 = QLabel(self.tab)
        self.label_position1.setObjectName(u"label_position1")
        self.label_position1.setGeometry(QRect(20, 560, 321, 21))
        self.label_position1.setFont(font1)
        self.label_13 = QLabel(self.tab)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setGeometry(QRect(680, 470, 701, 41))
        self.label_13.setFont(font1)
        self.label_velocity1 = QLabel(self.tab)
        self.label_velocity1.setObjectName(u"label_velocity1")
        self.label_velocity1.setGeometry(QRect(350, 560, 421, 21))
        self.label_velocity1.setFont(font1)
        self.label_Flag1 = QLabel(self.tab)
        self.label_Flag1.setObjectName(u"label_Flag1")
        self.label_Flag1.setGeometry(QRect(550, 540, 181, 21))
        self.label_Flag1.setFont(font1)
        self.groupBox_2 = QGroupBox(self.tab)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setGeometry(QRect(740, 30, 311, 431))
        self.groupBox_2.setFont(font1)
        self.pushButton_y1_up = QPushButton(self.groupBox_2)
        self.pushButton_y1_up.setObjectName(u"pushButton_y1_up")
        self.pushButton_y1_up.setGeometry(QRect(130, 10, 51, 61))
        self.pushButton_y1_up.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/up1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/up2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/up3.png);\n"
"}")
        self.pushButton_intercalation_auto1 = QPushButton(self.groupBox_2)
        self.pushButton_intercalation_auto1.setObjectName(u"pushButton_intercalation_auto1")
        self.pushButton_intercalation_auto1.setGeometry(QRect(20, 280, 91, 41))
        font3 = QFont()
        font3.setPointSize(15)
        self.pushButton_intercalation_auto1.setFont(font3)
        self.pushButton_x1_left = QPushButton(self.groupBox_2)
        self.pushButton_x1_left.setObjectName(u"pushButton_x1_left")
        self.pushButton_x1_left.setGeometry(QRect(60, 70, 61, 51))
        self.pushButton_x1_left.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/left1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/left2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/left3.png);\n"
"}")
        self.pushButton__x1_right = QPushButton(self.groupBox_2)
        self.pushButton__x1_right.setObjectName(u"pushButton__x1_right")
        self.pushButton__x1_right.setGeometry(QRect(180, 70, 61, 51))
        self.pushButton__x1_right.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/right1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/right2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/right3.png);\n"
"}")
        self.pushButton_y1_down = QPushButton(self.groupBox_2)
        self.pushButton_y1_down.setObjectName(u"pushButton_y1_down")
        self.pushButton_y1_down.setGeometry(QRect(130, 120, 51, 61))
        self.pushButton_y1_down.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/down1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/down2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/down3.png);\n"
"}")
        self.pushButton_intercalation1 = QPushButton(self.groupBox_2)
        self.pushButton_intercalation1.setObjectName(u"pushButton_intercalation1")
        self.pushButton_intercalation1.setGeometry(QRect(20, 380, 91, 41))
        self.pushButton_intercalation1.setFont(font3)
        self.pushButton_pullout1 = QPushButton(self.groupBox_2)
        self.pushButton_pullout1.setObjectName(u"pushButton_pullout1")
        self.pushButton_pullout1.setGeometry(QRect(200, 280, 91, 51))
        self.pushButton_pullout1.setFont(font3)
        self.pushButton_z1_up = QPushButton(self.groupBox_2)
        self.pushButton_z1_up.setObjectName(u"pushButton_z1_up")
        self.pushButton_z1_up.setGeometry(QRect(130, 190, 51, 61))
        self.pushButton_z1_up.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/up1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/up2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/up3.png);\n"
"}")
        self.pushButton_z1_down = QPushButton(self.groupBox_2)
        self.pushButton_z1_down.setObjectName(u"pushButton_z1_down")
        self.pushButton_z1_down.setGeometry(QRect(130, 260, 51, 61))
        self.pushButton_z1_down.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/down1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/down2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/down3.png);\n"
"}")
        self.pushButton_intercalation_manual1 = QPushButton(self.groupBox_2)
        self.pushButton_intercalation_manual1.setObjectName(u"pushButton_intercalation_manual1")
        self.pushButton_intercalation_manual1.setGeometry(QRect(20, 330, 91, 41))
        self.pushButton_intercalation_manual1.setFont(font3)
        self.pushButton_standby1 = QPushButton(self.groupBox_2)
        self.pushButton_standby1.setObjectName(u"pushButton_standby1")
        self.pushButton_standby1.setGeometry(QRect(200, 370, 91, 51))
        self.pushButton_standby1.setFont(font3)
        self.pushButton_stop1 = QPushButton(self.tab)
        self.pushButton_stop1.setObjectName(u"pushButton_stop1")
        self.pushButton_stop1.setGeometry(QRect(1100, 40, 101, 111))
        self.pushButton_stop1.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/stop.png);\n"
"}\n"
"QPushButton:hover {\n"
"    border-image: url(icons/stop2.png);\n"
"}\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/stop3.png);\n"
"}")
        self.pushButton_drop1 = QPushButton(self.tab)
        self.pushButton_drop1.setObjectName(u"pushButton_drop1")
        self.pushButton_drop1.setGeometry(QRect(1100, 170, 101, 111))
        self.pushButton_drop1.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/drop.png);\n"
"}\n"
"QPushButton:hover {\n"
"    border-image: url(icons/drop2.png);\n"
"}\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/drop3.png);\n"
"}")
        self.horizontalSlider_velocity_x1 = QSlider(self.tab)
        self.horizontalSlider_velocity_x1.setObjectName(u"horizontalSlider_velocity_x1")
        self.horizontalSlider_velocity_x1.setGeometry(QRect(740, 480, 121, 18))
        self.horizontalSlider_velocity_x1.setMinimum(0)
        self.horizontalSlider_velocity_x1.setMaximum(50)
        self.horizontalSlider_velocity_x1.setOrientation(Qt.Horizontal)
        self.horizontalSlider_velocity_y1 = QSlider(self.tab)
        self.horizontalSlider_velocity_y1.setObjectName(u"horizontalSlider_velocity_y1")
        self.horizontalSlider_velocity_y1.setGeometry(QRect(920, 480, 121, 18))
        self.horizontalSlider_velocity_y1.setMinimum(0)
        self.horizontalSlider_velocity_y1.setMaximum(50)
        self.horizontalSlider_velocity_y1.setOrientation(Qt.Horizontal)
        self.horizontalSlider_velocity_z1 = QSlider(self.tab)
        self.horizontalSlider_velocity_z1.setObjectName(u"horizontalSlider_velocity_z1")
        self.horizontalSlider_velocity_z1.setGeometry(QRect(1110, 480, 111, 18))
        self.horizontalSlider_velocity_z1.setMaximum(50)
        self.horizontalSlider_velocity_z1.setOrientation(Qt.Horizontal)
        self.pushButton_27 = QPushButton(self.tab)
        self.pushButton_27.setObjectName(u"pushButton_27")
        self.pushButton_27.setGeometry(QRect(1090, 290, 101, 161))
        self.pushButton_27.setFont(font1)
        self.label_transformer1 = QLabel(self.tab)
        self.label_transformer1.setObjectName(u"label_transformer1")
        self.label_transformer1.setGeometry(QRect(350, 520, 181, 21))
        self.label_transformer1.setFont(font1)
        self.label_pullout1 = QLabel(self.tab)
        self.label_pullout1.setObjectName(u"label_pullout1")
        self.label_pullout1.setGeometry(QRect(350, 540, 181, 21))
        self.label_pullout1.setFont(font1)
        self.label_LEDlight1 = QLabel(self.tab)
        self.label_LEDlight1.setObjectName(u"label_LEDlight1")
        self.label_LEDlight1.setGeometry(QRect(990, 520, 241, 21))
        self.label_LEDlight1.setFont(font1)
        self.label_LEDseat1 = QLabel(self.tab)
        self.label_LEDseat1.setObjectName(u"label_LEDseat1")
        self.label_LEDseat1.setGeometry(QRect(770, 520, 191, 21))
        self.label_LEDseat1.setFont(font1)
        self.pushButton_selfcheck1 = QPushButton(self.tab)
        self.pushButton_selfcheck1.setObjectName(u"pushButton_selfcheck1")
        self.pushButton_selfcheck1.setGeometry(QRect(330, 500, 71, 21))
        self.pushButton_selfcheck1.setFont(font1)
        self.pushButton_unload1 = QPushButton(self.tab)
        self.pushButton_unload1.setObjectName(u"pushButton_unload1")
        self.pushButton_unload1.setGeometry(QRect(240, 500, 81, 21))
        self.pushButton_unload1.setFont(font1)
        self.pushButton_ledlight1 = QPushButton(self.tab)
        self.pushButton_ledlight1.setObjectName(u"pushButton_ledlight1")
        self.pushButton_ledlight1.setGeometry(QRect(20, 500, 71, 21))
        self.pushButton_ledlight1.setFont(font1)
        self.label_11 = QLabel(self.tab)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setGeometry(QRect(510, 480, 131, 41))
        self.label_11.setFont(font1)
        self.horizontalSlider_led1 = QSlider(self.tab)
        self.horizontalSlider_led1.setObjectName(u"horizontalSlider_led1")
        self.horizontalSlider_led1.setGeometry(QRect(550, 490, 111, 18))
        self.horizontalSlider_led1.setMaximum(255)
        self.horizontalSlider_led1.setSingleStep(16)
        self.horizontalSlider_led1.setPageStep(16)
        self.horizontalSlider_led1.setOrientation(Qt.Horizontal)
        self.horizontalSlider_led1.setTickPosition(QSlider.TicksBelow)
        self.horizontalSlider_led1.setTickInterval(16)
        self.label_motion_status1 = QLabel(self.tab)
        self.label_motion_status1.setObjectName(u"label_motion_status1")
        self.label_motion_status1.setGeometry(QRect(20, 540, 181, 21))
        self.label_motion_status1.setFont(font1)
        self.label_motor_status1 = QLabel(self.tab)
        self.label_motor_status1.setObjectName(u"label_motor_status1")
        self.label_motor_status1.setGeometry(QRect(170, 540, 181, 21))
        self.label_motor_status1.setFont(font1)
        self.label_selfcheckdata_1 = QLabel(self.tab)
        self.label_selfcheckdata_1.setObjectName(u"label_selfcheckdata_1")
        self.label_selfcheckdata_1.setGeometry(QRect(20, 520, 151, 21))
        self.label_selfcheckdata_1.setFont(font1)
        self.label_intercalation_1 = QLabel(self.tab)
        self.label_intercalation_1.setObjectName(u"label_intercalation_1")
        self.label_intercalation_1.setGeometry(QRect(170, 520, 171, 21))
        self.label_intercalation_1.setFont(font1)
        self.pushButton_electrical1 = QPushButton(self.tab)
        self.pushButton_electrical1.setObjectName(u"pushButton_electrical1")
        self.pushButton_electrical1.setGeometry(QRect(410, 500, 91, 21))
        self.pushButton_electrical1.setFont(font1)
        self.lineEdit_x1 = QLineEdit(self.tab)
        self.lineEdit_x1.setObjectName(u"lineEdit_x1")
        self.lineEdit_x1.setGeometry(QRect(650, 550, 71, 20))
        self.lineEdit_y1 = QLineEdit(self.tab)
        self.lineEdit_y1.setObjectName(u"lineEdit_y1")
        self.lineEdit_y1.setGeometry(QRect(820, 550, 71, 20))
        self.lineEdit_z1 = QLineEdit(self.tab)
        self.lineEdit_z1.setObjectName(u"lineEdit_z1")
        self.lineEdit_z1.setGeometry(QRect(980, 550, 71, 20))
        self.pushButton_x1 = QPushButton(self.tab)
        self.pushButton_x1.setObjectName(u"pushButton_x1")
        self.pushButton_x1.setGeometry(QRect(730, 550, 75, 24))
        font4 = QFont()
        font4.setPointSize(12)
        self.pushButton_x1.setFont(font4)
        self.pushButton_y1 = QPushButton(self.tab)
        self.pushButton_y1.setObjectName(u"pushButton_y1")
        self.pushButton_y1.setGeometry(QRect(900, 550, 75, 24))
        self.pushButton_y1.setFont(font4)
        self.pushButton_z1 = QPushButton(self.tab)
        self.pushButton_z1.setObjectName(u"pushButton_z1")
        self.pushButton_z1.setGeometry(QRect(1060, 550, 75, 24))
        self.pushButton_z1.setFont(font4)
        self.label_positionstatus_x1 = QLabel(self.tab)
        self.label_positionstatus_x1.setObjectName(u"label_positionstatus_x1")
        self.label_positionstatus_x1.setGeometry(QRect(20, 580, 101, 16))
        self.label_positionstatus_x1.setFont(font1)
        self.label_positionstatus_y1 = QLabel(self.tab)
        self.label_positionstatus_y1.setObjectName(u"label_positionstatus_y1")
        self.label_positionstatus_y1.setGeometry(QRect(140, 580, 101, 16))
        self.label_positionstatus_y1.setFont(font1)
        self.label_positionstatus_z1 = QLabel(self.tab)
        self.label_positionstatus_z1.setObjectName(u"label_positionstatus_z1")
        self.label_positionstatus_z1.setGeometry(QRect(260, 580, 101, 16))
        self.label_positionstatus_z1.setFont(font1)
        self.label_velostatus_x1 = QLabel(self.tab)
        self.label_velostatus_x1.setObjectName(u"label_velostatus_x1")
        self.label_velostatus_x1.setGeometry(QRect(390, 580, 101, 16))
        self.label_velostatus_x1.setFont(font1)
        self.label_velostatus_y1 = QLabel(self.tab)
        self.label_velostatus_y1.setObjectName(u"label_velostatus_y1")
        self.label_velostatus_y1.setGeometry(QRect(520, 580, 101, 16))
        self.label_velostatus_y1.setFont(font1)
        self.label_velostatus_z1 = QLabel(self.tab)
        self.label_velostatus_z1.setObjectName(u"label_velostatus_z1")
        self.label_velostatus_z1.setGeometry(QRect(640, 580, 101, 16))
        self.label_velostatus_z1.setFont(font1)
        self.label_ellipse1 = QLabel(self.tab)
        self.label_ellipse1.setObjectName(u"label_ellipse1")
        self.label_ellipse1.setGeometry(QRect(50, 50, 640, 360))
        self.label_ellipse1.setStyleSheet(u"")
        self.tabWidget.addTab(self.tab, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.label_video2 = QLabel(self.tab_2)
        self.label_video2.setObjectName(u"label_video2")
        self.label_video2.setGeometry(QRect(20, 40, 671, 421))
        self.label_video2.setFont(font2)
        self.pushButton_chooseseat2 = QPushButton(self.tab_2)
        self.pushButton_chooseseat2.setObjectName(u"pushButton_chooseseat2")
        self.pushButton_chooseseat2.setGeometry(QRect(100, 470, 131, 41))
        self.pushButton_chooseseat2.setFont(font1)
        self.label_21 = QLabel(self.tab_2)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setGeometry(QRect(520, 470, 131, 41))
        self.label_21.setFont(font1)
        self.label_Flag2 = QLabel(self.tab_2)
        self.label_Flag2.setObjectName(u"label_Flag2")
        self.label_Flag2.setGeometry(QRect(550, 540, 181, 21))
        self.label_Flag2.setFont(font1)
        self.label_transformer2 = QLabel(self.tab_2)
        self.label_transformer2.setObjectName(u"label_transformer2")
        self.label_transformer2.setGeometry(QRect(350, 520, 181, 21))
        self.label_transformer2.setFont(font1)
        self.label_camera2 = QLabel(self.tab_2)
        self.label_camera2.setObjectName(u"label_camera2")
        self.label_camera2.setGeometry(QRect(550, 520, 211, 21))
        self.label_camera2.setFont(font1)
        self.horizontalSlider_led2 = QSlider(self.tab_2)
        self.horizontalSlider_led2.setObjectName(u"horizontalSlider_led2")
        self.horizontalSlider_led2.setGeometry(QRect(560, 480, 111, 18))
        self.horizontalSlider_led2.setMaximum(255)
        self.horizontalSlider_led2.setPageStep(16)
        self.horizontalSlider_led2.setOrientation(Qt.Horizontal)
        self.horizontalSlider_led2.setTickPosition(QSlider.TicksBelow)
        self.horizontalSlider_led2.setTickInterval(16)
        self.label_26 = QLabel(self.tab_2)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setGeometry(QRect(680, 470, 701, 41))
        self.label_26.setFont(font1)
        self.horizontalSlider_velocity_x2 = QSlider(self.tab_2)
        self.horizontalSlider_velocity_x2.setObjectName(u"horizontalSlider_velocity_x2")
        self.horizontalSlider_velocity_x2.setGeometry(QRect(740, 480, 121, 18))
        self.horizontalSlider_velocity_x2.setMaximum(500)
        self.horizontalSlider_velocity_x2.setOrientation(Qt.Horizontal)
        self.horizontalSlider_velocity_y2 = QSlider(self.tab_2)
        self.horizontalSlider_velocity_y2.setObjectName(u"horizontalSlider_velocity_y2")
        self.horizontalSlider_velocity_y2.setGeometry(QRect(920, 480, 121, 18))
        self.horizontalSlider_velocity_y2.setMaximum(500)
        self.horizontalSlider_velocity_y2.setOrientation(Qt.Horizontal)
        self.horizontalSlider_velocity_z2 = QSlider(self.tab_2)
        self.horizontalSlider_velocity_z2.setObjectName(u"horizontalSlider_velocity_z2")
        self.horizontalSlider_velocity_z2.setGeometry(QRect(1110, 480, 111, 18))
        self.horizontalSlider_velocity_z2.setMaximum(500)
        self.horizontalSlider_velocity_z2.setOrientation(Qt.Horizontal)
        self.groupBox_3 = QGroupBox(self.tab_2)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.groupBox_3.setGeometry(QRect(740, 30, 311, 431))
        self.pushButton_y2_up = QPushButton(self.groupBox_3)
        self.pushButton_y2_up.setObjectName(u"pushButton_y2_up")
        self.pushButton_y2_up.setGeometry(QRect(130, 10, 51, 61))
        self.pushButton_y2_up.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/up1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/up2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/up3.png);\n"
"}")
        self.pushButton_intercalation_auto2 = QPushButton(self.groupBox_3)
        self.pushButton_intercalation_auto2.setObjectName(u"pushButton_intercalation_auto2")
        self.pushButton_intercalation_auto2.setGeometry(QRect(20, 280, 91, 41))
        self.pushButton_intercalation_auto2.setFont(font3)
        self.pushButton_x2_left = QPushButton(self.groupBox_3)
        self.pushButton_x2_left.setObjectName(u"pushButton_x2_left")
        self.pushButton_x2_left.setGeometry(QRect(60, 70, 61, 51))
        self.pushButton_x2_left.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/left1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/left2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/left3.png);\n"
"}")
        self.pushButton_x2_right = QPushButton(self.groupBox_3)
        self.pushButton_x2_right.setObjectName(u"pushButton_x2_right")
        self.pushButton_x2_right.setGeometry(QRect(180, 70, 61, 51))
        self.pushButton_x2_right.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/right1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/right2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/right3.png);\n"
"}")
        self.pushButton_y2_down = QPushButton(self.groupBox_3)
        self.pushButton_y2_down.setObjectName(u"pushButton_y2_down")
        self.pushButton_y2_down.setGeometry(QRect(130, 120, 51, 61))
        self.pushButton_y2_down.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/down1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/down2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/down3.png);\n"
"}")
        self.pushButton_intercalation2 = QPushButton(self.groupBox_3)
        self.pushButton_intercalation2.setObjectName(u"pushButton_intercalation2")
        self.pushButton_intercalation2.setGeometry(QRect(20, 380, 91, 41))
        self.pushButton_intercalation2.setFont(font3)
        self.pushButton_pullout2 = QPushButton(self.groupBox_3)
        self.pushButton_pullout2.setObjectName(u"pushButton_pullout2")
        self.pushButton_pullout2.setGeometry(QRect(200, 280, 91, 51))
        self.pushButton_pullout2.setFont(font3)
        self.pushButton_z2_up = QPushButton(self.groupBox_3)
        self.pushButton_z2_up.setObjectName(u"pushButton_z2_up")
        self.pushButton_z2_up.setGeometry(QRect(130, 190, 51, 61))
        self.pushButton_z2_up.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/up1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/up2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/up3.png);\n"
"}")
        self.pushButton_z2_down = QPushButton(self.groupBox_3)
        self.pushButton_z2_down.setObjectName(u"pushButton_z2_down")
        self.pushButton_z2_down.setGeometry(QRect(130, 260, 51, 61))
        self.pushButton_z2_down.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/down1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/down2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/down3.png);\n"
"}")
        self.pushButton_intercalation_manual2 = QPushButton(self.groupBox_3)
        self.pushButton_intercalation_manual2.setObjectName(u"pushButton_intercalation_manual2")
        self.pushButton_intercalation_manual2.setGeometry(QRect(20, 330, 91, 41))
        self.pushButton_intercalation_manual2.setFont(font3)
        self.pushButton_standby2 = QPushButton(self.groupBox_3)
        self.pushButton_standby2.setObjectName(u"pushButton_standby2")
        self.pushButton_standby2.setGeometry(QRect(200, 370, 91, 51))
        self.pushButton_standby2.setFont(font3)
        self.pushButton_stop2 = QPushButton(self.tab_2)
        self.pushButton_stop2.setObjectName(u"pushButton_stop2")
        self.pushButton_stop2.setGeometry(QRect(1100, 40, 101, 111))
        self.pushButton_stop2.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/stop.png);\n"
"}\n"
"QPushButton:hover {\n"
"    border-image: url(icons/stop2.png);\n"
"}\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/stop3.png);\n"
"}")
        self.pushButton_drop2 = QPushButton(self.tab_2)
        self.pushButton_drop2.setObjectName(u"pushButton_drop2")
        self.pushButton_drop2.setGeometry(QRect(1100, 170, 101, 111))
        self.pushButton_drop2.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/drop.png);\n"
"}\n"
"QPushButton:hover {\n"
"    border-image: url(icons/drop2.png);\n"
"}\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/drop3.png);\n"
"}")
        self.pushButton_48 = QPushButton(self.tab_2)
        self.pushButton_48.setObjectName(u"pushButton_48")
        self.pushButton_48.setGeometry(QRect(1090, 290, 101, 161))
        self.pushButton_48.setFont(font1)
        self.label_LEDlight2 = QLabel(self.tab_2)
        self.label_LEDlight2.setObjectName(u"label_LEDlight2")
        self.label_LEDlight2.setGeometry(QRect(990, 520, 241, 21))
        self.label_LEDlight2.setFont(font1)
        self.label_LEDseat2 = QLabel(self.tab_2)
        self.label_LEDseat2.setObjectName(u"label_LEDseat2")
        self.label_LEDseat2.setGeometry(QRect(770, 520, 191, 21))
        self.label_LEDseat2.setFont(font1)
        self.label_pullout2 = QLabel(self.tab_2)
        self.label_pullout2.setObjectName(u"label_pullout2")
        self.label_pullout2.setGeometry(QRect(350, 540, 281, 21))
        self.label_pullout2.setFont(font1)
        self.label_velocity_2 = QLabel(self.tab_2)
        self.label_velocity_2.setObjectName(u"label_velocity_2")
        self.label_velocity_2.setGeometry(QRect(350, 560, 421, 21))
        self.label_velocity_2.setFont(font1)
        self.label_position_2 = QLabel(self.tab_2)
        self.label_position_2.setObjectName(u"label_position_2")
        self.label_position_2.setGeometry(QRect(20, 560, 321, 21))
        self.label_position_2.setFont(font1)
        self.pushButton_selfcheck2 = QPushButton(self.tab_2)
        self.pushButton_selfcheck2.setObjectName(u"pushButton_selfcheck2")
        self.pushButton_selfcheck2.setGeometry(QRect(330, 470, 71, 41))
        self.pushButton_selfcheck2.setFont(font1)
        self.pushButton_unload2 = QPushButton(self.tab_2)
        self.pushButton_unload2.setObjectName(u"pushButton_unload2")
        self.pushButton_unload2.setGeometry(QRect(240, 470, 81, 41))
        self.pushButton_unload2.setFont(font1)
        self.pushButton_ledlight2 = QPushButton(self.tab_2)
        self.pushButton_ledlight2.setObjectName(u"pushButton_ledlight2")
        self.pushButton_ledlight2.setGeometry(QRect(20, 470, 71, 41))
        self.pushButton_ledlight2.setFont(font1)
        self.label_motion_status2 = QLabel(self.tab_2)
        self.label_motion_status2.setObjectName(u"label_motion_status2")
        self.label_motion_status2.setGeometry(QRect(20, 540, 181, 21))
        self.label_motion_status2.setFont(font1)
        self.label_motor_status2 = QLabel(self.tab_2)
        self.label_motor_status2.setObjectName(u"label_motor_status2")
        self.label_motor_status2.setGeometry(QRect(170, 540, 181, 21))
        self.label_motor_status2.setFont(font1)
        self.label_selfcheckdata_2 = QLabel(self.tab_2)
        self.label_selfcheckdata_2.setObjectName(u"label_selfcheckdata_2")
        self.label_selfcheckdata_2.setGeometry(QRect(20, 520, 151, 21))
        self.label_selfcheckdata_2.setFont(font1)
        self.label_intercalation_2 = QLabel(self.tab_2)
        self.label_intercalation_2.setObjectName(u"label_intercalation_2")
        self.label_intercalation_2.setGeometry(QRect(170, 520, 171, 21))
        self.label_intercalation_2.setFont(font1)
        self.pushButton_electrical2 = QPushButton(self.tab_2)
        self.pushButton_electrical2.setObjectName(u"pushButton_electrical2")
        self.pushButton_electrical2.setGeometry(QRect(410, 470, 91, 41))
        self.pushButton_electrical2.setFont(font1)
        self.label_positionstatus_x2 = QLabel(self.tab_2)
        self.label_positionstatus_x2.setObjectName(u"label_positionstatus_x2")
        self.label_positionstatus_x2.setGeometry(QRect(20, 580, 101, 16))
        self.label_positionstatus_x2.setFont(font1)
        self.label_positionstatus_y2 = QLabel(self.tab_2)
        self.label_positionstatus_y2.setObjectName(u"label_positionstatus_y2")
        self.label_positionstatus_y2.setGeometry(QRect(140, 580, 101, 16))
        self.label_positionstatus_y2.setFont(font1)
        self.label_positionstatus_z2 = QLabel(self.tab_2)
        self.label_positionstatus_z2.setObjectName(u"label_positionstatus_z2")
        self.label_positionstatus_z2.setGeometry(QRect(260, 580, 101, 16))
        self.label_positionstatus_z2.setFont(font1)
        self.label_velostatus_x2 = QLabel(self.tab_2)
        self.label_velostatus_x2.setObjectName(u"label_velostatus_x2")
        self.label_velostatus_x2.setGeometry(QRect(390, 580, 101, 16))
        self.label_velostatus_x2.setFont(font1)
        self.label_velostatus_y2 = QLabel(self.tab_2)
        self.label_velostatus_y2.setObjectName(u"label_velostatus_y2")
        self.label_velostatus_y2.setGeometry(QRect(520, 580, 101, 16))
        self.label_velostatus_y2.setFont(font1)
        self.label_velostatus_z2 = QLabel(self.tab_2)
        self.label_velostatus_z2.setObjectName(u"label_velostatus_z2")
        self.label_velostatus_z2.setGeometry(QRect(640, 580, 101, 16))
        self.label_velostatus_z2.setFont(font1)
        self.lineEdit_x2 = QLineEdit(self.tab_2)
        self.lineEdit_x2.setObjectName(u"lineEdit_x2")
        self.lineEdit_x2.setGeometry(QRect(650, 550, 71, 20))
        self.pushButton_x2 = QPushButton(self.tab_2)
        self.pushButton_x2.setObjectName(u"pushButton_x2")
        self.pushButton_x2.setGeometry(QRect(730, 550, 75, 24))
        self.pushButton_x2.setFont(font4)
        self.lineEdit_y2 = QLineEdit(self.tab_2)
        self.lineEdit_y2.setObjectName(u"lineEdit_y2")
        self.lineEdit_y2.setGeometry(QRect(820, 550, 71, 20))
        self.pushButton_y2 = QPushButton(self.tab_2)
        self.pushButton_y2.setObjectName(u"pushButton_y2")
        self.pushButton_y2.setGeometry(QRect(900, 550, 75, 24))
        self.pushButton_y2.setFont(font4)
        self.lineEdit_z2 = QLineEdit(self.tab_2)
        self.lineEdit_z2.setObjectName(u"lineEdit_z2")
        self.lineEdit_z2.setGeometry(QRect(980, 550, 71, 20))
        self.pushButton_z2 = QPushButton(self.tab_2)
        self.pushButton_z2.setObjectName(u"pushButton_z2")
        self.pushButton_z2.setGeometry(QRect(1060, 550, 75, 24))
        self.pushButton_z2.setFont(font4)
        self.tabWidget.addTab(self.tab_2, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.label_video3 = QLabel(self.tab_3)
        self.label_video3.setObjectName(u"label_video3")
        self.label_video3.setGeometry(QRect(20, 40, 671, 421))
        self.label_video3.setFont(font2)
        self.pushButton_chooseseat3 = QPushButton(self.tab_3)
        self.pushButton_chooseseat3.setObjectName(u"pushButton_chooseseat3")
        self.pushButton_chooseseat3.setGeometry(QRect(100, 470, 131, 41))
        self.pushButton_chooseseat3.setFont(font1)
        self.label_2 = QLabel(self.tab_3)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(520, 470, 131, 41))
        self.label_2.setFont(font1)
        self.horizontalSlider_led3 = QSlider(self.tab_3)
        self.horizontalSlider_led3.setObjectName(u"horizontalSlider_led3")
        self.horizontalSlider_led3.setGeometry(QRect(560, 480, 111, 18))
        self.horizontalSlider_led3.setMaximum(255)
        self.horizontalSlider_led3.setPageStep(16)
        self.horizontalSlider_led3.setOrientation(Qt.Horizontal)
        self.horizontalSlider_led3.setTickPosition(QSlider.TicksBelow)
        self.horizontalSlider_led3.setTickInterval(16)
        self.label_Flag3 = QLabel(self.tab_3)
        self.label_Flag3.setObjectName(u"label_Flag3")
        self.label_Flag3.setGeometry(QRect(550, 540, 181, 21))
        self.label_Flag3.setFont(font1)
        self.label_camera3 = QLabel(self.tab_3)
        self.label_camera3.setObjectName(u"label_camera3")
        self.label_camera3.setGeometry(QRect(550, 520, 151, 21))
        self.label_camera3.setFont(font1)
        self.groupBox = QGroupBox(self.tab_3)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(740, 30, 311, 431))
        self.pushButton_y3_up = QPushButton(self.groupBox)
        self.pushButton_y3_up.setObjectName(u"pushButton_y3_up")
        self.pushButton_y3_up.setGeometry(QRect(130, 10, 51, 61))
        self.pushButton_y3_up.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/up1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/up2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/up3.png);\n"
"}")
        self.pushButton_intercalation_auto3 = QPushButton(self.groupBox)
        self.pushButton_intercalation_auto3.setObjectName(u"pushButton_intercalation_auto3")
        self.pushButton_intercalation_auto3.setGeometry(QRect(20, 280, 91, 41))
        self.pushButton_intercalation_auto3.setFont(font3)
        self.pushButton_x3_left = QPushButton(self.groupBox)
        self.pushButton_x3_left.setObjectName(u"pushButton_x3_left")
        self.pushButton_x3_left.setGeometry(QRect(60, 70, 61, 51))
        self.pushButton_x3_left.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/left1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/left2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/left3.png);\n"
"}")
        self.pushButton_x3_right = QPushButton(self.groupBox)
        self.pushButton_x3_right.setObjectName(u"pushButton_x3_right")
        self.pushButton_x3_right.setGeometry(QRect(180, 70, 61, 51))
        self.pushButton_x3_right.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/right1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/right2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/right3.png);\n"
"}")
        self.pushButton_y3_down = QPushButton(self.groupBox)
        self.pushButton_y3_down.setObjectName(u"pushButton_y3_down")
        self.pushButton_y3_down.setGeometry(QRect(130, 120, 51, 61))
        self.pushButton_y3_down.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/down1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/down2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/down3.png);\n"
"}")
        self.pushButton_intercalation3 = QPushButton(self.groupBox)
        self.pushButton_intercalation3.setObjectName(u"pushButton_intercalation3")
        self.pushButton_intercalation3.setGeometry(QRect(20, 380, 91, 41))
        self.pushButton_intercalation3.setFont(font3)
        self.pushButton_pullout3 = QPushButton(self.groupBox)
        self.pushButton_pullout3.setObjectName(u"pushButton_pullout3")
        self.pushButton_pullout3.setGeometry(QRect(200, 280, 91, 51))
        self.pushButton_pullout3.setFont(font3)
        self.pushButton_z3_up = QPushButton(self.groupBox)
        self.pushButton_z3_up.setObjectName(u"pushButton_z3_up")
        self.pushButton_z3_up.setGeometry(QRect(130, 190, 51, 61))
        self.pushButton_z3_up.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/up1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/up2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/up3.png);\n"
"}")
        self.pushButton_z3_down = QPushButton(self.groupBox)
        self.pushButton_z3_down.setObjectName(u"pushButton_z3_down")
        self.pushButton_z3_down.setGeometry(QRect(130, 260, 51, 61))
        self.pushButton_z3_down.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/down1.png);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-image: url(icons/down2.png);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/down3.png);\n"
"}")
        self.pushButton_intercalation_manual3 = QPushButton(self.groupBox)
        self.pushButton_intercalation_manual3.setObjectName(u"pushButton_intercalation_manual3")
        self.pushButton_intercalation_manual3.setGeometry(QRect(20, 330, 91, 41))
        self.pushButton_intercalation_manual3.setFont(font3)
        self.pushButton_standby3 = QPushButton(self.groupBox)
        self.pushButton_standby3.setObjectName(u"pushButton_standby3")
        self.pushButton_standby3.setGeometry(QRect(200, 370, 91, 51))
        self.pushButton_standby3.setFont(font3)
        self.pushButton_29 = QPushButton(self.tab_3)
        self.pushButton_29.setObjectName(u"pushButton_29")
        self.pushButton_29.setGeometry(QRect(1090, 290, 101, 161))
        self.pushButton_29.setFont(font1)
        self.pushButton_stop3 = QPushButton(self.tab_3)
        self.pushButton_stop3.setObjectName(u"pushButton_stop3")
        self.pushButton_stop3.setGeometry(QRect(1100, 40, 101, 111))
        self.pushButton_stop3.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/stop.png);\n"
"}\n"
"QPushButton:hover {\n"
"    border-image: url(icons/stop2.png);\n"
"}\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/stop3.png);\n"
"}")
        self.pushButton_drop3 = QPushButton(self.tab_3)
        self.pushButton_drop3.setObjectName(u"pushButton_drop3")
        self.pushButton_drop3.setGeometry(QRect(1100, 170, 101, 111))
        self.pushButton_drop3.setStyleSheet(u"QPushButton {\n"
"    border-image: url(icons/drop.png);\n"
"}\n"
"QPushButton:hover {\n"
"    border-image: url(icons/drop2.png);\n"
"}\n"
"QPushButton:pressed {\n"
"    border-image: url(icons/drop3.png);\n"
"}")
        self.pushButton_selfcheck3 = QPushButton(self.tab_3)
        self.pushButton_selfcheck3.setObjectName(u"pushButton_selfcheck3")
        self.pushButton_selfcheck3.setGeometry(QRect(330, 470, 71, 41))
        self.pushButton_selfcheck3.setFont(font1)
        self.label_transformer3 = QLabel(self.tab_3)
        self.label_transformer3.setObjectName(u"label_transformer3")
        self.label_transformer3.setGeometry(QRect(350, 520, 151, 21))
        self.label_transformer3.setFont(font1)
        self.label_19 = QLabel(self.tab_3)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setGeometry(QRect(680, 470, 701, 41))
        self.label_19.setFont(font1)
        self.horizontalSlider_velocity_x3 = QSlider(self.tab_3)
        self.horizontalSlider_velocity_x3.setObjectName(u"horizontalSlider_velocity_x3")
        self.horizontalSlider_velocity_x3.setGeometry(QRect(740, 480, 111, 18))
        self.horizontalSlider_velocity_x3.setMaximum(500)
        self.horizontalSlider_velocity_x3.setOrientation(Qt.Horizontal)
        self.horizontalSlider_velocity_y3 = QSlider(self.tab_3)
        self.horizontalSlider_velocity_y3.setObjectName(u"horizontalSlider_velocity_y3")
        self.horizontalSlider_velocity_y3.setGeometry(QRect(920, 480, 111, 18))
        self.horizontalSlider_velocity_y3.setMaximum(500)
        self.horizontalSlider_velocity_y3.setOrientation(Qt.Horizontal)
        self.horizontalSlider_velocity_z3 = QSlider(self.tab_3)
        self.horizontalSlider_velocity_z3.setObjectName(u"horizontalSlider_velocity_z3")
        self.horizontalSlider_velocity_z3.setGeometry(QRect(1110, 480, 111, 18))
        self.horizontalSlider_velocity_z3.setMaximum(500)
        self.horizontalSlider_velocity_z3.setOrientation(Qt.Horizontal)
        self.label_velocity_3 = QLabel(self.tab_3)
        self.label_velocity_3.setObjectName(u"label_velocity_3")
        self.label_velocity_3.setGeometry(QRect(350, 560, 421, 21))
        self.label_velocity_3.setFont(font1)
        self.label_pullout3 = QLabel(self.tab_3)
        self.label_pullout3.setObjectName(u"label_pullout3")
        self.label_pullout3.setGeometry(QRect(350, 540, 181, 21))
        self.label_pullout3.setFont(font1)
        self.label_position_3 = QLabel(self.tab_3)
        self.label_position_3.setObjectName(u"label_position_3")
        self.label_position_3.setGeometry(QRect(20, 560, 321, 21))
        self.label_position_3.setFont(font1)
        self.label_LEDseat3 = QLabel(self.tab_3)
        self.label_LEDseat3.setObjectName(u"label_LEDseat3")
        self.label_LEDseat3.setGeometry(QRect(770, 520, 151, 21))
        self.label_LEDseat3.setFont(font1)
        self.label_LEDlight3 = QLabel(self.tab_3)
        self.label_LEDlight3.setObjectName(u"label_LEDlight3")
        self.label_LEDlight3.setGeometry(QRect(990, 520, 151, 21))
        self.label_LEDlight3.setFont(font1)
        self.pushButton_unload3 = QPushButton(self.tab_3)
        self.pushButton_unload3.setObjectName(u"pushButton_unload3")
        self.pushButton_unload3.setGeometry(QRect(240, 470, 81, 41))
        self.pushButton_unload3.setFont(font1)
        self.pushButton_ledlight3 = QPushButton(self.tab_3)
        self.pushButton_ledlight3.setObjectName(u"pushButton_ledlight3")
        self.pushButton_ledlight3.setGeometry(QRect(20, 470, 71, 41))
        self.pushButton_ledlight3.setFont(font1)
        self.label_motion_status3 = QLabel(self.tab_3)
        self.label_motion_status3.setObjectName(u"label_motion_status3")
        self.label_motion_status3.setGeometry(QRect(20, 540, 181, 21))
        self.label_motion_status3.setFont(font1)
        self.label_motor_status3 = QLabel(self.tab_3)
        self.label_motor_status3.setObjectName(u"label_motor_status3")
        self.label_motor_status3.setGeometry(QRect(170, 540, 181, 21))
        self.label_motor_status3.setFont(font1)
        self.label_selfcheckdata_3 = QLabel(self.tab_3)
        self.label_selfcheckdata_3.setObjectName(u"label_selfcheckdata_3")
        self.label_selfcheckdata_3.setGeometry(QRect(20, 520, 151, 21))
        self.label_selfcheckdata_3.setFont(font1)
        self.label_intercalation_3 = QLabel(self.tab_3)
        self.label_intercalation_3.setObjectName(u"label_intercalation_3")
        self.label_intercalation_3.setGeometry(QRect(170, 520, 151, 21))
        self.label_intercalation_3.setFont(font1)
        self.pushButton_electrical3 = QPushButton(self.tab_3)
        self.pushButton_electrical3.setObjectName(u"pushButton_electrical3")
        self.pushButton_electrical3.setGeometry(QRect(410, 470, 91, 41))
        self.pushButton_electrical3.setFont(font1)
        self.label_positionstatus_x3 = QLabel(self.tab_3)
        self.label_positionstatus_x3.setObjectName(u"label_positionstatus_x3")
        self.label_positionstatus_x3.setGeometry(QRect(20, 580, 101, 16))
        self.label_positionstatus_x3.setFont(font1)
        self.label_positionstatus_y3 = QLabel(self.tab_3)
        self.label_positionstatus_y3.setObjectName(u"label_positionstatus_y3")
        self.label_positionstatus_y3.setGeometry(QRect(140, 580, 101, 16))
        self.label_positionstatus_y3.setFont(font1)
        self.label_positionstatus_z3 = QLabel(self.tab_3)
        self.label_positionstatus_z3.setObjectName(u"label_positionstatus_z3")
        self.label_positionstatus_z3.setGeometry(QRect(260, 580, 101, 16))
        self.label_positionstatus_z3.setFont(font1)
        self.label_velostatus_x3 = QLabel(self.tab_3)
        self.label_velostatus_x3.setObjectName(u"label_velostatus_x3")
        self.label_velostatus_x3.setGeometry(QRect(390, 580, 101, 16))
        self.label_velostatus_x3.setFont(font1)
        self.label_velostatus_y3 = QLabel(self.tab_3)
        self.label_velostatus_y3.setObjectName(u"label_velostatus_y3")
        self.label_velostatus_y3.setGeometry(QRect(520, 580, 101, 16))
        self.label_velostatus_y3.setFont(font1)
        self.label_velostatus_z3 = QLabel(self.tab_3)
        self.label_velostatus_z3.setObjectName(u"label_velostatus_z3")
        self.label_velostatus_z3.setGeometry(QRect(640, 580, 101, 16))
        self.label_velostatus_z3.setFont(font1)
        self.pushButton_z3 = QPushButton(self.tab_3)
        self.pushButton_z3.setObjectName(u"pushButton_z3")
        self.pushButton_z3.setGeometry(QRect(1060, 550, 75, 24))
        self.pushButton_z3.setFont(font4)
        self.lineEdit_z3 = QLineEdit(self.tab_3)
        self.lineEdit_z3.setObjectName(u"lineEdit_z3")
        self.lineEdit_z3.setGeometry(QRect(980, 550, 71, 20))
        self.pushButton_y3 = QPushButton(self.tab_3)
        self.pushButton_y3.setObjectName(u"pushButton_y3")
        self.pushButton_y3.setGeometry(QRect(900, 550, 75, 24))
        self.pushButton_y3.setFont(font4)
        self.lineEdit_y3 = QLineEdit(self.tab_3)
        self.lineEdit_y3.setObjectName(u"lineEdit_y3")
        self.lineEdit_y3.setGeometry(QRect(820, 550, 71, 20))
        self.pushButton_x3 = QPushButton(self.tab_3)
        self.pushButton_x3.setObjectName(u"pushButton_x3")
        self.pushButton_x3.setGeometry(QRect(730, 550, 75, 24))
        self.pushButton_x3.setFont(font4)
        self.lineEdit_x3 = QLineEdit(self.tab_3)
        self.lineEdit_x3.setObjectName(u"lineEdit_x3")
        self.lineEdit_x3.setGeometry(QRect(650, 550, 71, 20))
        self.tabWidget.addTab(self.tab_3, "")

        self.gridLayout.addWidget(self.tabWidget, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1280, 36))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_camera1.setText(QCoreApplication.translate("MainWindow", u"\u76f8\u673a\u72b6\u6001\uff1a", None))
        self.pushButton_chooseseat1.setText(QCoreApplication.translate("MainWindow", u"\u673a\u4f4d\u9009\u62e9\uff1a\u80cc\u9a7c\u4f4d", None))
        self.label_video1.setText(QCoreApplication.translate("MainWindow", u"\u56fe\u50cf\u663e\u793a\u533a\u57df", None))
        self.label_position1.setText(QCoreApplication.translate("MainWindow", u"\u7535\u673a\u4f4d\u7f6e:x:         y:         z:", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"   x\u8f74\u901f\u5ea6:                                 y\u8f74\u901f\u5ea6:                                     z\u8f74\u901f\u5ea6:", None))
        self.label_velocity1.setText(QCoreApplication.translate("MainWindow", u"\u7535\u673a\u901f\u5ea6:x:         y:         z:", None))
        self.label_Flag1.setText(QCoreApplication.translate("MainWindow", u"\u6807\u5fd7\u7269\u8bc6\u522b\u72b6\u6001\uff1a", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"GroupBox", None))
        self.pushButton_y1_up.setText("")
        self.pushButton_intercalation_auto1.setText(QCoreApplication.translate("MainWindow", u"\u81ea\u52a8\u63d2\u5408", None))
        self.pushButton_x1_left.setText("")
        self.pushButton__x1_right.setText("")
        self.pushButton_y1_down.setText("")
        self.pushButton_intercalation1.setText(QCoreApplication.translate("MainWindow", u"\u505c\u6b62\u63d2\u5408", None))
        self.pushButton_pullout1.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u62d4\u51fa", None))
        self.pushButton_z1_up.setText("")
        self.pushButton_z1_down.setText("")
        self.pushButton_intercalation_manual1.setText(QCoreApplication.translate("MainWindow", u"\u624b\u52a8\u63d2\u5408", None))
        self.pushButton_standby1.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u5f85\u673a", None))
        self.pushButton_stop1.setText("")
        self.pushButton_drop1.setText("")
        self.pushButton_27.setText(QCoreApplication.translate("MainWindow", u"2D\u63d2\u62d4\u793a\u610f\u56fe", None))
        self.label_transformer1.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u72b6\u6001\uff1a", None))
        self.label_pullout1.setText(QCoreApplication.translate("MainWindow", u"\u63d2\u62d4\u673a\u6784\u72b6\u6001\uff1a", None))
        self.label_LEDlight1.setText(QCoreApplication.translate("MainWindow", u"LED\u4eae\u5ea6\uff1a", None))
        self.label_LEDseat1.setText(QCoreApplication.translate("MainWindow", u"LED\u673a\u4f4d\uff1a", None))
        self.pushButton_selfcheck1.setText(QCoreApplication.translate("MainWindow", u"\u81ea\u68c0\u5f00\u542f", None))
        self.pushButton_unload1.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u5378\u8f7d", None))
        self.pushButton_ledlight1.setText(QCoreApplication.translate("MainWindow", u"LED\u4eae\u5ea6", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"\u4eae\u5ea6\uff1a", None))
        self.label_motion_status1.setText(QCoreApplication.translate("MainWindow", u"\u8fd0\u52a8\u72b6\u6001\uff1a", None))
        self.label_motor_status1.setText(QCoreApplication.translate("MainWindow", u"\u7535\u6c14\u72b6\u6001\uff1a", None))
        self.label_selfcheckdata_1.setText(QCoreApplication.translate("MainWindow", u"\u81ea\u68c0\u53cd\u9988\uff1a", None))
        self.label_intercalation_1.setText(QCoreApplication.translate("MainWindow", u"\u63d2\u5408\u5230\u4f4d\u63d0\u793a\uff1a", None))
        self.pushButton_electrical1.setText(QCoreApplication.translate("MainWindow", u"\u80cc\u9a7c\u4f4d\u4e0a\u7535", None))
        self.pushButton_x1.setText(QCoreApplication.translate("MainWindow", u"x", None))
        self.pushButton_y1.setText(QCoreApplication.translate("MainWindow", u"y", None))
        self.pushButton_z1.setText(QCoreApplication.translate("MainWindow", u"z", None))
        self.label_positionstatus_x1.setText(QCoreApplication.translate("MainWindow", u"x\u4f4d\u7f6e\u72b6\u6001:", None))
        self.label_positionstatus_y1.setText(QCoreApplication.translate("MainWindow", u"y\u4f4d\u7f6e\u72b6\u6001:", None))
        self.label_positionstatus_z1.setText(QCoreApplication.translate("MainWindow", u"z\u4f4d\u7f6e\u72b6\u6001:", None))
        self.label_velostatus_x1.setText(QCoreApplication.translate("MainWindow", u"x\u901f\u5ea6\u72b6\u6001:", None))
        self.label_velostatus_y1.setText(QCoreApplication.translate("MainWindow", u"y\u901f\u5ea6\u72b6\u6001:", None))
        self.label_velostatus_z1.setText(QCoreApplication.translate("MainWindow", u"z\u901f\u5ea6\u72b6\u6001:", None))
        self.label_ellipse1.setText(QCoreApplication.translate("MainWindow", u"\u692d\u5706\u663e\u793a\u533a\u57df", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("MainWindow", u"\u80cc\u9a7c\u4f4d", None))
        self.label_video2.setText(QCoreApplication.translate("MainWindow", u"\u56fe\u50cf\u663e\u793a\u533a\u57df", None))
        self.pushButton_chooseseat2.setText(QCoreApplication.translate("MainWindow", u"\u673a\u4f4d\u9009\u62e9\uff1a\u5de6\u5f26\u4fa7", None))
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"\u4eae\u5ea6\uff1a", None))
        self.label_Flag2.setText(QCoreApplication.translate("MainWindow", u"\u6807\u5fd7\u7269\u8bc6\u522b\u72b6\u6001\uff1a", None))
        self.label_transformer2.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u72b6\u6001\uff1a", None))
        self.label_camera2.setText(QCoreApplication.translate("MainWindow", u"\u76f8\u673a\u72b6\u6001\uff1a", None))
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"   x\u8f74\u901f\u5ea6:                                 y\u8f74\u901f\u5ea6:                                     z\u8f74\u901f\u5ea6:", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"GroupBox", None))
        self.pushButton_y2_up.setText("")
        self.pushButton_intercalation_auto2.setText(QCoreApplication.translate("MainWindow", u"\u81ea\u52a8\u63d2\u5408", None))
        self.pushButton_x2_left.setText("")
        self.pushButton_x2_right.setText("")
        self.pushButton_y2_down.setText("")
        self.pushButton_intercalation2.setText(QCoreApplication.translate("MainWindow", u"\u505c\u6b62\u63d2\u5408", None))
        self.pushButton_pullout2.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u62d4\u51fa", None))
        self.pushButton_z2_up.setText("")
        self.pushButton_z2_down.setText("")
        self.pushButton_intercalation_manual2.setText(QCoreApplication.translate("MainWindow", u"\u624b\u52a8\u63d2\u5408", None))
        self.pushButton_standby2.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u5f85\u673a", None))
        self.pushButton_stop2.setText("")
        self.pushButton_drop2.setText("")
        self.pushButton_48.setText(QCoreApplication.translate("MainWindow", u"2D\u63d2\u62d4\u793a\u610f\u56fe", None))
        self.label_LEDlight2.setText(QCoreApplication.translate("MainWindow", u"LED\u4eae\u5ea6\uff1a", None))
        self.label_LEDseat2.setText(QCoreApplication.translate("MainWindow", u"LED\u673a\u4f4d\uff1a", None))
        self.label_pullout2.setText(QCoreApplication.translate("MainWindow", u"\u63d2\u62d4\u673a\u6784\u72b6\u6001\uff1a", None))
        self.label_velocity_2.setText(QCoreApplication.translate("MainWindow", u"\u7535\u673a\u901f\u5ea6:x:         y:         z:", None))
        self.label_position_2.setText(QCoreApplication.translate("MainWindow", u"\u7535\u673a\u4f4d\u7f6e:x:         y:         z:", None))
        self.pushButton_selfcheck2.setText(QCoreApplication.translate("MainWindow", u"\u81ea\u68c0\u5f00\u542f", None))
        self.pushButton_unload2.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u5378\u8f7d", None))
        self.pushButton_ledlight2.setText(QCoreApplication.translate("MainWindow", u"LED\u4eae\u5ea6", None))
        self.label_motion_status2.setText(QCoreApplication.translate("MainWindow", u"\u8fd0\u52a8\u72b6\u6001\uff1a", None))
        self.label_motor_status2.setText(QCoreApplication.translate("MainWindow", u"\u7535\u6c14\u72b6\u6001\uff1a", None))
        self.label_selfcheckdata_2.setText(QCoreApplication.translate("MainWindow", u"\u81ea\u68c0\u53cd\u9988\uff1a", None))
        self.label_intercalation_2.setText(QCoreApplication.translate("MainWindow", u"\u63d2\u5408\u5230\u4f4d\u63d0\u793a\uff1a", None))
        self.pushButton_electrical2.setText(QCoreApplication.translate("MainWindow", u"\u5de6\u5f26\u4fa7\u5f26\u4e0a\u7535", None))
        self.label_positionstatus_x2.setText(QCoreApplication.translate("MainWindow", u"x\u4f4d\u7f6e\u72b6\u6001:", None))
        self.label_positionstatus_y2.setText(QCoreApplication.translate("MainWindow", u"y\u4f4d\u7f6e\u72b6\u6001:", None))
        self.label_positionstatus_z2.setText(QCoreApplication.translate("MainWindow", u"z\u4f4d\u7f6e\u72b6\u6001:", None))
        self.label_velostatus_x2.setText(QCoreApplication.translate("MainWindow", u"x\u901f\u5ea6\u72b6\u6001:", None))
        self.label_velostatus_y2.setText(QCoreApplication.translate("MainWindow", u"y\u901f\u5ea6\u72b6\u6001:", None))
        self.label_velostatus_z2.setText(QCoreApplication.translate("MainWindow", u"z\u901f\u5ea6\u72b6\u6001:", None))
        self.pushButton_x2.setText(QCoreApplication.translate("MainWindow", u"x", None))
        self.pushButton_y2.setText(QCoreApplication.translate("MainWindow", u"y", None))
        self.pushButton_z2.setText(QCoreApplication.translate("MainWindow", u"z", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("MainWindow", u"\u5de6\u5f26\u4fa7", None))
        self.label_video3.setText(QCoreApplication.translate("MainWindow", u"\u56fe\u50cf\u663e\u793a\u533a\u57df", None))
        self.pushButton_chooseseat3.setText(QCoreApplication.translate("MainWindow", u"\u673a\u4f4d\u9009\u62e9\uff1a\u53f3\u5f26\u4fa7", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"\u4eae\u5ea6\uff1a", None))
        self.label_Flag3.setText(QCoreApplication.translate("MainWindow", u"\u6807\u5fd7\u7269\u8bc6\u522b\u72b6\u6001\uff1a", None))
        self.label_camera3.setText(QCoreApplication.translate("MainWindow", u"\u76f8\u673a\u72b6\u6001\uff1a", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"GroupBox", None))
        self.pushButton_y3_up.setText("")
        self.pushButton_intercalation_auto3.setText(QCoreApplication.translate("MainWindow", u"\u81ea\u52a8\u63d2\u5408", None))
        self.pushButton_x3_left.setText("")
        self.pushButton_x3_right.setText("")
        self.pushButton_y3_down.setText("")
        self.pushButton_intercalation3.setText(QCoreApplication.translate("MainWindow", u"\u505c\u6b62\u63d2\u5408", None))
        self.pushButton_pullout3.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u62d4\u51fa", None))
        self.pushButton_z3_up.setText("")
        self.pushButton_z3_down.setText("")
        self.pushButton_intercalation_manual3.setText(QCoreApplication.translate("MainWindow", u"\u624b\u52a8\u63d2\u5408", None))
        self.pushButton_standby3.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u5f85\u673a", None))
        self.pushButton_29.setText(QCoreApplication.translate("MainWindow", u"2D\u63d2\u62d4\u793a\u610f\u56fe", None))
        self.pushButton_stop3.setText("")
        self.pushButton_drop3.setText("")
        self.pushButton_selfcheck3.setText(QCoreApplication.translate("MainWindow", u"\u81ea\u68c0\u5f00\u542f", None))
        self.label_transformer3.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u72b6\u6001\uff1a", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"   x\u8f74\u901f\u5ea6:                                 y\u8f74\u901f\u5ea6:                                     z\u8f74\u901f\u5ea6:", None))
        self.label_velocity_3.setText(QCoreApplication.translate("MainWindow", u"\u7535\u673a\u901f\u5ea6:x:         y:         z:", None))
        self.label_pullout3.setText(QCoreApplication.translate("MainWindow", u"\u63d2\u62d4\u673a\u6784\u72b6\u6001\uff1a", None))
        self.label_position_3.setText(QCoreApplication.translate("MainWindow", u"\u7535\u673a\u4f4d\u7f6e:x:         y:         z:", None))
        self.label_LEDseat3.setText(QCoreApplication.translate("MainWindow", u"LED\u673a\u4f4d\uff1a", None))
        self.label_LEDlight3.setText(QCoreApplication.translate("MainWindow", u"LED\u4eae\u5ea6\uff1a", None))
        self.pushButton_unload3.setText(QCoreApplication.translate("MainWindow", u"\u7535\u7f38\u5378\u8f7d", None))
        self.pushButton_ledlight3.setText(QCoreApplication.translate("MainWindow", u"LED\u4eae\u5ea6", None))
        self.label_motion_status3.setText(QCoreApplication.translate("MainWindow", u"\u8fd0\u52a8\u72b6\u6001\uff1a", None))
        self.label_motor_status3.setText(QCoreApplication.translate("MainWindow", u"\u7535\u6c14\u72b6\u6001\uff1a", None))
        self.label_selfcheckdata_3.setText(QCoreApplication.translate("MainWindow", u"\u81ea\u68c0\u53cd\u9988\uff1a", None))
        self.label_intercalation_3.setText(QCoreApplication.translate("MainWindow", u"\u63d2\u5408\u5230\u4f4d\u63d0\u793a\uff1a", None))
        self.pushButton_electrical3.setText(QCoreApplication.translate("MainWindow", u"\u53f3\u5f26\u4fa7\u5f26\u4e0a\u7535", None))
        self.label_positionstatus_x3.setText(QCoreApplication.translate("MainWindow", u"x\u4f4d\u7f6e\u72b6\u6001:", None))
        self.label_positionstatus_y3.setText(QCoreApplication.translate("MainWindow", u"y\u4f4d\u7f6e\u72b6\u6001:", None))
        self.label_positionstatus_z3.setText(QCoreApplication.translate("MainWindow", u"z\u4f4d\u7f6e\u72b6\u6001:", None))
        self.label_velostatus_x3.setText(QCoreApplication.translate("MainWindow", u"x\u901f\u5ea6\u72b6\u6001:", None))
        self.label_velostatus_y3.setText(QCoreApplication.translate("MainWindow", u"y\u901f\u5ea6\u72b6\u6001:", None))
        self.label_velostatus_z3.setText(QCoreApplication.translate("MainWindow", u"z\u901f\u5ea6\u72b6\u6001:", None))
        self.pushButton_z3.setText(QCoreApplication.translate("MainWindow", u"z", None))
        self.pushButton_y3.setText(QCoreApplication.translate("MainWindow", u"y", None))
        self.pushButton_x3.setText(QCoreApplication.translate("MainWindow", u"x", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("MainWindow", u"\u53f3\u5f26\u4fa7", None))
    # retranslateUi

