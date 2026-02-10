from PySide6.QtCore import Slot,Signal,QObject
from PySide6 import QtCore
from PySide6 import QtGui
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton
from Ui_untitled import Ui_MainWindow
#from untitled_ui import Ui_MainWindow
import cv2
import numpy as np
import struct
from CANTransmitter import CANTransmitter
from threading import Thread
import time
import numpy as np
from ImageReader import ImageReader
from easydict import EasyDict as edict
import yaml
class ImageEmitter(QObject):
    imageChanged = Signal(np.ndarray)

    def update_image(self, new_image):
        self.imageChanged.emit(new_image)

class SignalEmitter(QObject):
    textChanged = Signal(list)

    def update_text(self,new_text):
        self.textChanged.emit(new_text)
class ChooseEmitter():
    def __init__(self):
        self.textChanged = Signal(list)
class MainWindow(QMainWindow):

    def __init__(self,config):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        pixmap_top = QtGui.QPixmap('target.png')
        pixmap_left = QtGui.QPixmap('target.png')
        resized_pixmap1 = pixmap_top.scaled(640, 360, QtCore.Qt.KeepAspectRatio)
        resized_pixmap2 = pixmap_left.scaled(640, 360, QtCore.Qt.KeepAspectRatio)
        self.ui.label_ellipse1.setPixmap(resized_pixmap1)
        self.ui.label_ellipse2.setPixmap(resized_pixmap2)

        self.can  = CANTransmitter()
    
        self.control_frequency = 0.1
        self.img_emitter = ImageEmitter()
        top_reader = ImageReader()
        left_reader = ImageReader()
        right_reader = ImageReader()
        self.readers = [top_reader,left_reader,right_reader]
        top_reader.add_callback(self.img_emitter.update_image)
        left_reader.add_callback(self.img_emitter.update_image)
        right_reader.add_callback(self.img_emitter.update_image)
        

        self.signal_dict = {}
        self.signal_dict['elec_emitter'] = SignalEmitter()
        self.signal_dict['selfcheck_emitter'] = SignalEmitter()
        self.signal_dict['motion_emitter'] = SignalEmitter()
        self.signal_dict['intercalation_emitter'] = SignalEmitter()
        self.signal_dict['camera_emitter'] = SignalEmitter()
        self.signal_dict['positioning_emitter'] = SignalEmitter()
        self.signal_dict['cylinder_emitter'] = SignalEmitter()
        self.signal_dict['pullout_emitter'] = SignalEmitter()
        self.signal_dict['led_emitter'] = SignalEmitter()
        self.can.add_signal(self.signal_dict)
      
        self.selfcheck_feedback = {
            0: "设备正常",
            1: "摄像头故障",
            2: "x轴电机故障",
            3: "y轴电机故障",
            4: "z轴电机故障"
        }

        self.intercalation_feedback = {
            0:"未插合",
            1:"插合到位",
            2:"插合异常"
        }

        self.positoning_feedback = {
            0:"成功",
            1:"无法识别",
            2:"倾角过大"
        }

        self.led_feedback = {
            0:"未选择",
            1:"背驼灯",
            2:"左舷侧灯",
            3:"右舷侧灯"
        }

        self.pullout_feedback = {
            0:"待机",
            1:"已拔出",
            2:"拔出失败"
        }

        self.cylinder_feedback = {
            0:"待机",
            1:"已卸载",
            2:"卸载失败"
        }

        self.data_selfcheck = [0x00,0x00,0x00]
        self.data_unload = [0x00,0x00,0x00]
        self.data_pullout = [0x00,0x00,0x00]
        self.data_intercalation_close = 0x00
        self.data_chooseseat = [0x00,0x00,0x00]
        self.data_ledseat = [0x01,0x02,0x03]
        self.data_ledlight = [0x00,0x00,0x00]
        self.data_elec = 0
        
        self.velo_value_x = [0,0,0]
        self.velo_value_y = [0,0,0]
        self.velo_value_z = [0,0,0]
        self.position_xyz = [0,0,0]
        self.volocity_xyz = [0,0,0]
        self.ui.horizontalSlider_velocity_x1.setValue(20)
        self.ui.horizontalSlider_velocity_y1.setValue(20)
        self.ui.horizontalSlider_velocity_z1.setValue(20)

        self._timestampP = [[0,0,0],[0,0,0],[0,0,0]]
        self._timestampV = [[0,0,0],[0,0,0],[0,0,0]]
        self._refreshPosition = [[False,False,False],[False,False,False],[False,False,False]]
        self._refreshVelo = [[False,False,False],[False,False,False],[False,False,False]]

        self.videos = [self.ui.label_video1,self.ui.label_video2,self.ui.label_video3]
        self.selfcheck_pushbutton = [self.ui.pushButton_selfcheck1,self.ui.pushButton_selfcheck2,self.ui.pushButton_selfcheck3]
        self.chooseseat_pushbutton= [self.ui.pushButton_chooseseat1,self.ui.pushButton_chooseseat2,self.ui.pushButton_chooseseat3]
        self.unload_pushbutton = [self.ui.pushButton_unload1,self.ui.pushButton_unload2,self.ui.pushButton_unload3]
        self.pullout_pushbutton = [self.ui.pushButton_pullout1,self.ui.pushButton_pullout2,self.ui.pushButton_pullout3]
        self.lineEditX = [self.ui.lineEdit_x1,self.ui.lineEdit_x1,self.ui.lineEdit_x1]
        self.lineEditY = [self.ui.lineEdit_y1,self.ui.lineEdit_y1,self.ui.lineEdit_y1]
        self.lineEditZ = [self.ui.lineEdit_z1,self.ui.lineEdit_z1,self.ui.lineEdit_z1]
        self.horizontalSlider_led = [self.ui.horizontalSlider_led1,self.ui.horizontalSlider_led2,self.ui.horizontalSlider_led3]
        self.label_flag = [self.ui.label_Flag1,self.ui.label_Flag2,self.ui.label_Flag3]
        self.label_camera = [self.ui.label_camera1,self.ui.label_camera2,self.ui.label_camera3]
        self.label_pullout = [self.ui.label_pullout1,self.ui.label_pullout2,self.ui.label_pullout3]
        self.label_transformer = [self.ui.label_transformer1,self.ui.label_transformer2,self.ui.label_transformer3]
        self.label_LEDseat = [self.ui.label_LEDseat1,self.ui.label_LEDseat2,self.ui.label_LEDseat3]
        self.label_LEDlight = [self.ui.label_LEDlight1,self.ui.label_LEDlight2,self.ui.label_LEDlight3]
        self.label_intercalation = [self.ui.label_intercalation_1,self.ui.label_intercalation_2,self.ui.label_intercalation_3]
        self.label_selfcheckdata = [self.ui.label_selfcheckdata_1,self.ui.label_selfcheckdata_2,self.ui.label_selfcheckdata_3]
        self.label_motor_status = [self.ui.label_motor_status1,self.ui.label_motor_status2,self.ui.label_motor_status3]
        self.label_velostatus = [[self.ui.label_velostatus_x1,self.ui.label_velostatus_x2,self.ui.label_velostatus_x3],
                             [self.ui.label_velostatus_y1,self.ui.label_velostatus_y2,self.ui.label_velostatus_y3],
                             [self.ui.label_velostatus_z1,self.ui.label_velostatus_z2,self.ui.label_velostatus_z3]]
        self.label_positionstatus = [[self.ui.label_positionstatus_x1,self.ui.label_positionstatus_x2,self.ui.label_positionstatus_x3],
                                [self.ui.label_positionstatus_y1,self.ui.label_positionstatus_y2,self.ui.label_positionstatus_y3],
                                 [ self.ui.label_positionstatus_z1, self.ui.label_positionstatus_z2, self.ui.label_positionstatus_z3]]
        self.x_slider = [self.ui.horizontalSlider_velocity_x1,self.ui.horizontalSlider_velocity_x2,self.ui.horizontalSlider_velocity_x3]
        self.y_slider = [self.ui.horizontalSlider_velocity_y1,self.ui.horizontalSlider_velocity_y2,self.ui.horizontalSlider_velocity_y3]
        self.z_slider = [self.ui.horizontalSlider_velocity_z1,self.ui.horizontalSlider_velocity_z2,self.ui.horizontalSlider_velocity_z3]

        
        self.start_control_threads()
        self.bind()

    def start_control_threads(self):
        Thread(target=self.heartbeat_thread).start()
        Thread(target=self.circulate_recieved_check).start()

    def circulate_recieved_check(self):
        uid = self.ui.tabWidget.currentIndex()
        labels = ['x','y','z']
        while True:
            time.sleep(0.5)
            for i in range(3):
                if self._refreshPosition[uid][i]:
                    self._timestampP[uid][i] = time.time()
                    self._refreshPosition[uid][i] = False
                
                if (time.time() - self._timestampP[uid][i]) > 3:
                    self.label_positionstatus[uid][i].setText(f"{labels[i]}轴位置:离线")
                else:
                    self.label_positionstatus[uid][i].setText(f"{labels[i]}轴位置:在线")

                if self._refreshVelo[uid][i]:
                    self._timestampV[uid][i] = time.time()
                    self._refreshVelo[uid][i] = False
                if (time.time() - self._timestampV[uid][i]) > 3:
                    self.label_velostatus[uid][i].setText(f"{labels[i]}轴速度:离线")
                else:
                    self.label_velostatus[uid][i].setText(f"{labels[i]}轴速度:在线")       

    def heartbeat_thread(self):
        while True:
            time.sleep(0.5)
            self.can.send_msg(0x18CC4121,[0xAA,0xBB,0x00,0x00,0x00,0x00,0x00,0x00])

    def bind(self):
        self.ui.pushButton_selfcheck1.clicked.connect(self.send_selfcheck)
        self.ui.pushButton_selfcheck2.clicked.connect(self.send_selfcheck)
        self.ui.pushButton_selfcheck3.clicked.connect(self.send_selfcheck)

        self.ui.pushButton_electrical1.clicked.connect(self.send_electrical)
        self.ui.pushButton_electrical2.clicked.connect(self.send_electrical)
        self.ui.pushButton_electrical3.clicked.connect(self.send_electrical)
        
        self.ui.pushButton_intercalation_auto1.clicked.connect(self.send_interlacation_auto)
        self.ui.pushButton_intercalation_auto2.clicked.connect(self.send_interlacation_auto)
        self.ui.pushButton_intercalation_auto3.clicked.connect(self.send_interlacation_auto)
        self.ui.pushButton_intercalation_manual1.clicked.connect(self.send_interlacation_manual)
        self.ui.pushButton_intercalation_manual2.clicked.connect(self.send_interlacation_manual)
        self.ui.pushButton_intercalation_manual3.clicked.connect(self.send_interlacation_manual)
        self.ui.pushButton_intercalation1.clicked.connect(self.send_interlacation_close)
        self.ui.pushButton_intercalation2.clicked.connect(self.send_interlacation_close)
        self.ui.pushButton_intercalation3.clicked.connect(self.send_interlacation_close)

        self.ui.pushButton_pullout1.clicked.connect(self.send_pullout)
        self.ui.pushButton_pullout2.clicked.connect(self.send_pullout)
        self.ui.pushButton_pullout3.clicked.connect(self.send_pullout)
        self.ui.pushButton_standby1.clicked.connect(self.send_standby)
        self.ui.pushButton_standby2.clicked.connect(self.send_standby)
        self.ui.pushButton_standby3.clicked.connect(self.send_standby)

        self.ui.pushButton_unload1.clicked.connect(self.send_unload)
        self.ui.pushButton_unload2.clicked.connect(self.send_unload)
        self.ui.pushButton_unload3.clicked.connect(self.send_unload)

        self.ui.pushButton_ledlight1.clicked.connect(self.send_led)
        self.ui.pushButton_ledlight2.clicked.connect(self.send_led)
        self.ui.pushButton_ledlight3.clicked.connect(self.send_led)

        self.ui.pushButton_chooseseat1.clicked.connect(self.send_chooseseat)
        self.ui.pushButton_chooseseat2.clicked.connect(self.send_chooseseat)
        self.ui.pushButton_chooseseat3.clicked.connect(self.send_chooseseat)

        self.ui.pushButton__x1_right.pressed.connect(self.index_press_xright)
        self.ui.pushButton_x2_right.pressed.connect(self.index_press_xright)
        self.ui.pushButton_x3_right.pressed.connect(self.index_press_xright)
        self.ui.pushButton__x1_right.released.connect(self.index_release_xright)
        self.ui.pushButton_x2_right.released.connect(self.index_release_xright)
        self.ui.pushButton_x3_right.released.connect(self.index_release_xright)

        self.ui.pushButton_x1_left.pressed.connect(self.index_press_xleft)
        self.ui.pushButton_x2_left.pressed.connect(self.index_press_xleft)
        self.ui.pushButton_x3_left.pressed.connect(self.index_press_xleft)
        self.ui.pushButton_x1_left.released.connect(self.index_release_xleft)
        self.ui.pushButton_x2_left.released.connect(self.index_release_xleft)
        self.ui.pushButton_x3_left.released.connect(self.index_release_xleft)

        self.ui.pushButton_y1_up.pressed.connect(self.index_press_yup)
        self.ui.pushButton_y2_up.pressed.connect(self.index_press_yup)
        self.ui.pushButton_y3_up.pressed.connect(self.index_press_yup)
        self.ui.pushButton_y1_up.released.connect(self.index_release_yup)
        self.ui.pushButton_y2_up.released.connect(self.index_release_yup)
        self.ui.pushButton_y3_up.released.connect(self.index_release_yup)

        self.ui.pushButton_y1_down.pressed.connect(self.index_press_ydown)
        self.ui.pushButton_y2_down.pressed.connect(self.index_press_ydown)
        self.ui.pushButton_y3_down.pressed.connect(self.index_press_ydown)
        self.ui.pushButton_y1_down.released.connect(self.index_release_ydown)
        self.ui.pushButton_y2_down.released.connect(self.index_release_ydown)
        self.ui.pushButton_y3_down.released.connect(self.index_release_ydown)

        self.ui.pushButton_z1_up.pressed.connect(self.index_press_zup)
        self.ui.pushButton_z2_up.pressed.connect(self.index_press_zup)
        self.ui.pushButton_z3_up.pressed.connect(self.index_press_zup)
        self.ui.pushButton_z1_up.released.connect(self.index_release_zup)
        self.ui.pushButton_z2_up.released.connect(self.index_release_zup)
        self.ui.pushButton_z3_up.released.connect(self.index_release_zup)

        self.ui.pushButton_z1_down.pressed.connect(self.index_press_zdown)
        self.ui.pushButton_z2_down.pressed.connect(self.index_press_zdown)
        self.ui.pushButton_z3_down.pressed.connect(self.index_press_zdown)
        self.ui.pushButton_z1_down.released.connect(self.index_release_zdown)
        self.ui.pushButton_z2_down.released.connect(self.index_release_zdown)
        self.ui.pushButton_z3_down.released.connect(self.index_release_zdown)

        self.ui.pushButton_x1.clicked.connect(self.send_positionx)
        self.ui.pushButton_x2.clicked.connect(self.send_positionx)
        self.ui.pushButton_x3.clicked.connect(self.send_positionx)
        self.ui.pushButton_y1.clicked.connect(self.send_positiony)
        self.ui.pushButton_y2.clicked.connect(self.send_positiony)
        self.ui.pushButton_y3.clicked.connect(self.send_positiony)
        self.ui.pushButton_z1.clicked.connect(self.send_positionz)
        self.ui.pushButton_z2.clicked.connect(self.send_positionz)
        self.ui.pushButton_z3.clicked.connect(self.send_positionz)

        self.ui.pushButton_stop1.clicked.connect(self.stop)
        self.ui.pushButton_stop2.clicked.connect(self.stop)
        self.ui.pushButton_stop2.clicked.connect(self.stop)

        self.ui.pushButton_drop1.clicked.connect(self.extract_cable)
        
        self.signal_dict['elec_emitter'].textChanged.connect(self.electricalStatus)
        self.signal_dict['selfcheck_emitter'].textChanged.connect(self.selfCheck)
        self.signal_dict['motion_emitter'].textChanged.connect(self.motion_changed)
        self.signal_dict['intercalation_emitter'].textChanged.connect(self.intercalationStutus)
        self.signal_dict['camera_emitter'].textChanged.connect(self.cameraStatus)
        self.signal_dict['positioning_emitter'].textChanged.connect(self.positoningStatus)
        self.signal_dict['cylinder_emitter'].textChanged.connect(self.cylingderUnloading)
        self.signal_dict['pullout_emitter'].textChanged.connect(self.pulloutStatus)
        self.signal_dict['led_emitter'].textChanged.connect(self.ledstatus)
        
        self.img_emitter.imageChanged.connect(self.update_image)

    def update_image(self, img):
        idx = self.ui.tabWidget.currentIndex()
        img = cv2.resize(img,(640,480))
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img = img.astype(np.uint32)
        q_img = (255 << 24 | img[:,:,0] << 16 | img[:,:,1] << 8 | img[:,:,2]).flatten()
        q_img = QtGui.QImage(q_img, 640, 480, QtGui.QImage.Format_RGB32)
        pix = QtGui.QPixmap.fromImage(q_img)
        self.videos[idx].setPixmap(pix)
        # self.ui.label_20.setPixmap(pix)
        # self.ui.label.setPixmap(pix)

    def index_press_xright(self):
        uid = self.ui.tabWidget.currentIndex()
        velo = self.x_slider[uid].value()
        self.velo_value_x[uid] = velo
        velo = -velo
        packed_num = struct.pack('>h',velo)
        #idx = self.machine_id_list[uid]['x']
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x01,packed_num[0],packed_num[1]])

    def index_release_xright(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x01,0,0])
      
    def index_press_xleft(self):
        uid = self.ui.tabWidget.currentIndex()
        velo = self.x_slider[uid].value()
        
        self.velo_value_x[uid] = velo
       
        packed_num = struct.pack('>h',velo)
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x01,packed_num[0],packed_num[1]])

    def index_release_xleft(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x01,0,0])

    def index_press_yup(self):
        uid = self.ui.tabWidget.currentIndex()
        velo = self.y_slider[uid].value()
        self.velo_value_y[uid] = velo
        velo = -velo
        packed_num = struct.pack('>h',velo)

        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x02,packed_num[0],packed_num[1]])
    
    def index_release_yup(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x02,0,0])
    
    def index_press_ydown(self):
        uid = self.ui.tabWidget.currentIndex()
        velo = self.y_slider[uid].value()
        
        self.velo_value_y[uid] = velo
        packed_num = struct.pack('>h',velo)
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x02,packed_num[0],packed_num[1]])

    def index_release_ydown(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x02,0,0])

    def index_press_zup(self):
        uid = self.ui.tabWidget.currentIndex()
        velo = self.z_slider[uid].value()
        self.velo_value_z[uid] = velo
        packed_num = struct.pack('>h',velo)
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x03,packed_num[0],packed_num[1]])
    
    def index_release_zup(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x03,0,0])
    
    def index_press_zdown(self):
        uid = self.ui.tabWidget.currentIndex()
        velo = self.z_slider[uid].value()
        velo = -velo
        self.velo_value_z[uid] = velo
        packed_num = struct.pack('>h',velo)
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x03,packed_num[0],packed_num[1]])
    
    def index_release_zdown(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x53,0x03,0,0])

    def send_selfcheck(self):
        uid = self.ui.tabWidget.currentIndex()
        if self.data_selfcheck[uid] == 0x00:
            self.data_selfcheck[uid] = 0x01
            self.selfcheck_pushbutton[uid].setText("自检关闭")
        elif self.data_selfcheck[uid] == 0x01:
            self.data_selfcheck[uid] = 0x00
            self.selfcheck_pushbutton[uid].setText("自检开启")
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x52,self.data_selfcheck[uid]])

    def send_interlacation_close(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x54,self.data_intercalation_close])
            
    def send_interlacation_auto(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x54,0x01])

    def send_interlacation_manual(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x54,0x02])

    def send_positionx(self,number):
        uid = self.ui.tabWidget.currentIndex()
        text = self.lineEditX[uid].text()
        number = float(text)
        number *= 10
        number = int(number)
        packed_num = struct.pack('>h',number)
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x5A,0x01,packed_num[0],packed_num[1]])
    
    def send_positiony(self):
        uid = self.ui.tabWidget.currentIndex()
        text = self.lineEditY[uid].text()
        number = float(text)
        number *= 10
        number = int(number)
        packed_num = struct.pack('>h',number)
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x5A,0x02,packed_num[0],packed_num[1]])
    
    def send_positionz(self):
        uid = self.ui.tabWidget.currentIndex()
        text = self.lineEditZ[uid].text()
        number = float(text)
        number *= 10
        number = int(number)
        packed_num = struct.pack('>h',number)
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x5A,0x03,packed_num[0],packed_num[1]])                         

    def send_unload(self):
        uid = self.ui.tabWidget.currentIndex()
        if self.data_unload[uid] == 0x00:
            self.data_unload[uid] = 0x01
            self.unload_pushbutton[uid].setText("电缸待机")
        elif self.data_unload[uid] == 0x01:
            self.data_unload[uid] = 0x00
            self.unload_pushbutton[uid].setText("电缸卸载")
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x54,self.data_unload[uid]])

    def send_pullout(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x54,0x01])
    
    def send_standby(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x54,0x00])

    def send_chooseseat(self):
        uid = self.ui.tabWidget.currentIndex()
        if self.data_chooseseat[uid] == 0x00:
            self.data_chooseseat[uid] |= 1 << (5 + uid)
            self.chooseseat_pushbutton[uid].setText("不选择")
        elif self.data_chooseseat[uid] == (0x00 | 1 << (5 + uid)):
            self.data_chooseseat[uid] = 0x00
            self.chooseseat_pushbutton[uid].setText(f"机位选择: {'背驼位' if uid == 0 else ('左弦侧' if uid == 1 else '右弦侧')}")
        self.can.send_msg(0xC0E4121, [0x00, 0x00, 0x00, 0x55, self.data_chooseseat[uid]])

    def send_electrical(self):
            top_state = self.data_elec & 0x01
            left_state = self.data_elec>>1 & 0x01
            right_state = self.data_elec>>2 & 0x01
            states = [top_state,left_state,right_state]
            directions = ["背驼位","左弦侧","右弦侧"]
            ele_buttons = [self.ui.pushButton_electrical1,
                           self.ui.pushButton_electrical2,
                           self.ui.pushButton_electrical3]
            idx = self.ui.tabWidget.currentIndex()
            if states[idx]:
                self.data_elec &= (0<<idx)
                ele_buttons[idx].setText(f"{directions[idx]}上电")
                
            elif states[idx] == 0:
                self.data_elec |= (1<<idx)
                ele_buttons[idx].setText(f"{directions[idx]}下电")
            self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x51,self.data_elec])
            self.readers[idx].start()

            content = self.ui.lineEdit_x1.text()
         
    def stop(self):
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x51,0x00])

    def send_led(self):
        uid = self.ui.tabWidget.currentIndex()
        if uid in range(3):
            self.data_ledlight[uid] = self.horizontalSlider_led[uid].value()
            self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x59,self.data_ledseat[uid],self.data_ledlight[uid]])

    @Slot()
    def electricalStatus(self,new_eletrical_status):
        elcstatus_id = new_eletrical_status[0]
        uid = self.ui.tabWidget.currentIndex()
        elc_status = {0:"离线",
                      1:"在线"}
        if elcstatus_id == int(str(14512141),16):
            self.label_motor_status[uid].setText(f"电气状态:{elc_status[new_eletrical_status[1]>>uid &1]}")

    @Slot()
    def selfCheck(self, new_self_check):
        selfcheck_id = new_self_check[0]
        uid = self.ui.tabWidget.currentIndex()
        if selfcheck_id == int(str(14522141), 16):
            feedback_text = self.selfcheck_feedback.get(new_self_check[1], "")
            self.label_selfcheckdata[uid].setText(f"自检反馈:{feedback_text}")

    @Slot()
    def motion_changed(self, new_motion):
        motion_id, motion_axis, motion_state, *data = new_motion
        uid = self.ui.tabWidget.currentIndex()
        if motion_id == int(str(14532141),16):
            position = struct.unpack('>h', bytes(data[2:4]))[0] / 10
            velocity = struct.unpack('>h', bytes(data[0:2]))[0] / 10

            position_index = motion_axis - 1
            self._refreshPosition[position_index] = True
            self._refreshVelo[position_index] = True
            self.position_xyz[position_index] = position
            self.volocity_xyz[position_index] = velocity

            if motion_state == 0:
                status_text = "正常"
            elif motion_state == 1:
                status_text = "异常"

            labels = [self.ui.label_motion_status1, self.ui.label_motion_status2, self.ui.label_motion_status3]
            positions = [self.ui.label_position1, self.ui.label_position_2, self.ui.label_position_3]
            velocities = [self.ui.label_velocity1, self.ui.label_velocity_2, self.ui.label_velocity_3]

            labels[uid].setText(f"运动状态:{status_text}")
            positions[uid].setText(f"电机位置:x:{self.position_xyz[0]}mm y:{self.position_xyz[1]}mm z:{self.position_xyz[2]}mm")
            velocities[uid].setText(f"电机速度:x:{self.volocity_xyz[0]}mm/s y:{self.volocity_xyz[1]}mm/s z:{self.volocity_xyz[2]}mm/s")
           
    @Slot()
    def intercalationStutus(self,new_intercalation_status):
        itcstatus_id = new_intercalation_status[0]
        uid = self.ui.tabWidget.currentIndex()
        if itcstatus_id == int(str(14542141),16):
            feedback_text = self.intercalation_feedback.get(new_intercalation_status[1], "")
            self.label_intercalation[uid].setText(f"插合到位提示:{feedback_text}")
    
    def extract_cable(self):
        idx = self.ui.tabWidget.currentIndex()
        self.can.send_msg(0xC0E4121,[0x00,0x00,0x00,0x59,self.data_ledseat[2],self.data_ledlight[2]])

    @Slot()
    def cameraStatus(self, new_camera_status):
        camera_id = new_camera_status[0]
        uid = self.ui.tabWidget.currentIndex()
        if camera_id == int(str(14552141),16):
            status_labels = {
                0: "离线",
                1: "在线"
            }
            self.label_camera[uid].setText(f"相机状态:背驼相机{status_labels[(new_camera_status[1] & 1 << uid) >> uid]}")

    @Slot()
    def positoningStatus(self,new_positioning_status):
        posstatus = new_positioning_status[0]
        uid = self.ui.tabWidget.currentIndex()
        if posstatus == int(str(14562141),16):
            feedback_text = self.positoning_feedback.get(new_positioning_status[1], "")
            self.label_flag[uid].setText(f"标志物识别状态:{feedback_text}")

    @Slot()
    def cylingderUnloading(self,new_cylinder_unloading):
        cylinstatus = new_cylinder_unloading[0]
        uid = self.ui.tabWidget.currentIndex()
        if cylinstatus == int(str(14572141),16):
            feedback_text = self.cylinder_feedback.get(new_cylinder_unloading[1], "")
            self.label_transformer[uid].setText(f"电缸状态:{feedback_text}")

    @Slot()
    def pulloutStatus(self,new_pullout_status):
        pullstatus = new_pullout_status[0]
        uid = self.ui.tabWidget.currentIndex()
        if pullstatus == int(str(14582141),16):
            feedback_text = self.pullout_feedback.get(new_pullout_status[1], "")
            self.label_pullout[uid].setText(f"插拔机构状态:{feedback_text}")
            
    @Slot()
    def ledstatus(self,new_led_status):
        ledseat = new_led_status[0]
        uid = self.ui.tabWidget.currentIndex()
        if ledseat== int(str(14592141),16):
            feedback_text = self.led_feedback.get(new_led_status[1], "")
            self.label_LEDseat[uid].setText(f"LED机位:{feedback_text}")
            
            if 0 < new_led_status[2] < 255:
                light_value = new_led_status[2]
                self.label_LEDlight[uid].setText(f"LED亮度:{light_value}")

if __name__ == "__main__":
    configs = yaml.safe_load(open("config/config.yaml"))
    configs = edict(configs)
    app = QApplication([])
    window = MainWindow(configs)
    window.show()
    app.exec()