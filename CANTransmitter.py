#-*- coding: utf-8 -*-
from ctypes import cdll, c_ushort, c_char, c_ubyte, c_uint
from _ctypes import Structure
from _ctypes import *
import time
import argparse
import struct
import numpy as np
import os
import threading
#1.CAN系列接口卡信息的数据类型。
class PyVCIBOARD_INFO(Structure):
    _fields_ = [
        ("hw_Version", c_ushort),
        ("fw_Version", c_ushort),
        ("dr_Version", c_ushort),
        ("in_Version", c_ushort),
        ("irq_Num", c_ushort),
        ("can_Num", c_ubyte),
        ("str_Serial_Num", c_char*20),
        ("str_hw_Type", c_char*40),
        ("Reserved", c_ushort*4)
        ]
#2.定义CAN信息帧的数据类型。
class PyVCI_CAN_OBJ(Structure):
    _fields_ = [
        ("ID", c_uint),
        ("TimeStamp", c_uint),
        ("TimeFlag", c_ubyte),
        ("SendType", c_ubyte),
        ("RemoteFlag", c_ubyte),
        ("ExternFlag", c_ubyte),
        ("DataLen", c_ubyte),
        ("Data", c_ubyte*8),
        ("Reserved", c_ubyte*3)
        ]
class PyVCI_CAN_STATUS(Structure):
    _fields_ = [
        ("c_uint", c_ubyte),
        ("regMode", c_ubyte),
        ("regStatus", c_ubyte),
        ("regALCapture", c_ubyte),
        ("regECCapture", c_ubyte),
        ("regEWLimit", c_ubyte),
        ("regRECounter", c_ubyte),
        ("regTECounter", c_ubyte),
        ("Reserved", c_uint)
        ]
#4.定义错误信息的数据类型。
class PyVCI_ERR_INFO(Structure):
    _fields_ = [
        ("ErrCode", c_uint),
        ("Passive_ErrData", c_ubyte*3),
        ("ArLost_ErrData", c_ubyte)
        ]
#5.定义初始化CAN的数据类型
class PyVCI_INIT_CONFIG(Structure):
    _fields_ = [
        ("AccCode", c_uint),
        ("AccMask", c_uint),
        ("Reserved", c_uint),
        ("Filter", c_ubyte),
        ("Timing0", c_ubyte),
        ("Timing1", c_ubyte),
        ("Mode", c_ubyte)
        ]
    


class CANTransmitter():
    libUSBCAN = None
    count = 0   #数据列表中，用来存储列表序号。
    runFlag = True
    #接口卡类型定义
    VCI_USBCAN1 = 3
    VCI_USBCAN_E_U = 20
    
    def __init__(self,bitrate=250000):
        if os.name == 'nt':
            self.libUSBCAN = cdll.LoadLibrary(".\\ControlCAN.dll")
        else:
            self.libUSBCAN = cdll.LoadLibrary('ControlCAN.dll')
        self.init_flag = self.canInit(bitrate)
        # self.hand_info_transmit_buffer = [0,92,0,0,  0.0,0.0,0.0,0.0,0.0,0.0,  0,0,0,0, 0,0,0,0,0]
        # self.motor_zero_pos = [0x6000,0xA000,0x9000,0x5000,0x8000]
        # self.grasp_motor_pos = [0xC000,0x5000]
        self.position_instay_flag = False
        #self.cmd_angle = [0,0,0,0,0]
        #self.hand_line_info = [0,0,0,0,0,0]
        #self.hand_angle_info = [0,0,0,0,0,0]
        self.transform = True
        self.self_check = 0
        self.electric_contrl = 0
        self.hand_shake = 0
        self.motor_crtl = 0
        self.signal = None
        self.choose_seat_1 = 0
        self.content = 0
        self.camera_status = 0
        
        #self.cur_angle = [0,0,0,0,0]
    def add_signal(self,signal):
        self.signal = signal

    def send_msg(self,id,data):
        send=PyVCI_CAN_OBJ()
        send.ID=id
        send.SendType=0
        send.RemoteFlag=0
        send.ExternFlag=1
        send.DataLen=len(data)
        for i in range(send.DataLen):
            send.Data[i] = data[i]
        
        if(self.libUSBCAN.VCI_Transmit(self.VCI_USBCAN1, 0, 0, byref(send), 1) == 1):
            return #print(f'send id:{send.ID} success!')
        else:
            print(f"send message failed.ID:{send.ID}")

    def check_send(self):
        reclen=0
        rec = (PyVCI_CAN_OBJ*300)()   
        i=0
        j=0
        ind=0
        while True:
            time.sleep(0.1) 
            reclen=self.libUSBCAN.VCI_Receive(self.VCI_USBCAN1,0,ind,byref(rec),100,100)
            if(reclen>0):
                while(j<reclen):
                    return [rec[j].ID,rec[j].Data[0],rec[j].Data[1],rec[j].Data[2],rec[j].Data[3],rec[j].Data[4],rec[j].Data[5],rec[j].Data[6],rec[j].Data[7]]


    def receive_func(self):
        reclen=0
        rec = (PyVCI_CAN_OBJ*300)()   #接收缓存，设为300为佳。
        #recList = rec[1000]
        i=0
        j=0
        ind=0
        while True:
            time.sleep(0.1)    #100ms读取一次
            reclen=self.libUSBCAN.VCI_Receive(self.VCI_USBCAN1,0,ind,byref(rec),100,100)
            #print(f"started rec len:{reclen}")
            if(reclen>0):   #调用接收函数，如果有数据，进行数据处理显示。
                while(j<reclen):
                    #print("CAN%d ID:0x%08X"%(ind+1,rec[j].ID))
                    #print(rec[j].ID,rec[j].Data[0],rec[j].Data[1],rec[j].Data[2],rec[j].Data[3],rec[j].Data[4],rec[j].Data[5],rec[j].Data[6],rec[j].Data[7])
                    #print(len(rec[j].Data))            ->> 8
                    #self.signal['circulate_recieved_check'].update_text([rec[j].ID,rec[j].Data[0],rec[j].Data[1],rec[j].Data[2],rec[j].Data[3],rec[j].Data[4],rec[j].Data[5],rec[j].Data[6],rec[j].Data[7]])
                    if rec[j].ExternFlag==1 and rec[j].ID == int(str(14512141),16):
                        self.signal['elec_emitter'].update_text([rec[j].ID,rec[j].Data[0]])
                    if rec[j].ExternFlag==1 and rec[j].ID == int(str(14522141),16):
                        self.signal['selfcheck_emitter'].update_text([rec[j].ID,rec[j].Data[0]])
                    if rec[j].ExternFlag==1 and rec[j].ID == int(str(14532141),16):
                        self.signal['motion_emitter'].update_text([rec[j].ID,rec[j].Data[0],rec[j].Data[1],rec[j].Data[2],rec[j].Data[3],rec[j].Data[4],rec[j].Data[5],rec[j].Data[6],rec[j].Data[7]])
                    if rec[j].ExternFlag==1 and rec[j].ID == int(str(14542141),16):
                        self.signal['intercalation_emitter'].update_text([rec[j].ID,rec[j].Data[0]])
                    if rec[j].ExternFlag==1 and rec[j].ID == int(str(14552141),16):
                        self.signal['camera_emitter'].update_text([rec[j].ID,rec[j].Data[0]])
                    if rec[j].ExternFlag==1 and rec[j].ID == int(str(14562141),16):
                        self.signal['positioning_emitter'].update_text([rec[j].ID,rec[j].Data[0]])
                    if rec[j].ExternFlag==1 and rec[j].ID == int(str(14572141),16):
                        self.signal['cylinder_emitter'].update_text([rec[j].ID,rec[j].Data[0]])
                    if rec[j].ExternFlag==1 and rec[j].ID == int(str(14582141),16):
                        self.signal['pullout_emitter'].update_text([rec[j].ID,rec[j].Data[0]])
                    if rec[j].ExternFlag==1 and rec[j].ID == int(str(14592141),16):
                        self.signal['led_emitter'].update_text([rec[j].ID,rec[j].Data[0],rec[j].Data[1]])
                    self.content = rec[j].ID>>16

                    j=j+1
                j=0
        print("Receive thread exit\n") #退出接收线程

    def canInit(self,bitrate=250000):
        #print(">>this is hello !")   #指示程序已运行
        openDevice = self.libUSBCAN.VCI_OpenDevice
        openDevice.argtype = [c_uint, c_uint, c_uint]
        openDevice.restype = c_uint
        
        if(openDevice(self.VCI_USBCAN1,0,0)==1):#打开设备
            print(">>open deivce success!")#打开设备成功
        else:
            print(">>open deivce error!")
            return False
        
        Py_BOARD_INFO = PyVCIBOARD_INFO()
        readBoardInfo = self.libUSBCAN.VCI_ReadBoardInfo
        readBoardInfo.argtype = [c_uint, c_uint, POINTER(PyVCIBOARD_INFO)]
        readBoardInfo.restype = c_uint
        
        if(readBoardInfo(self.VCI_USBCAN1,0,byref(Py_BOARD_INFO))==1):   #读取设备序列号、版本等信息。
            print(">>Get VCI_ReadBoardInfo success!")
            # print(Py_BOARD_INFO.hw_Version)
            # print(Py_BOARD_INFO.fw_Version)
            # print(Py_BOARD_INFO.dr_Version)
            # print(Py_BOARD_INFO.in_Version)
        else:
            print(">>Get VCI_ReadBoardInfo error!")
            return False
        
        #初始化参数，严格参数二次开发函数库说明书。
        initCAN = self.libUSBCAN.VCI_InitCAN
        initCAN.argtype = [c_uint, c_uint, c_uint,POINTER(PyVCI_INIT_CONFIG)]
        initCAN.restype = c_uint
        
        config = PyVCI_INIT_CONFIG()
        config.AccCode=0x00000000
        config.AccMask=0x00000000
        config.Filter=8             #允许所有类型的数据
        if bitrate == 100000:
            config.Timing0=0x04     
            config.Timing1=0x1C
        elif bitrate == 500000:
            config.Timing0=0x00
            config.Timing1=0x1C
        elif bitrate == 50000:
            config.Timing0=0x09
            config.Timing1=0x1C

        elif bitrate == 1000000:
            config.Timing0=0x00
            config.Timing1=0x14
        elif bitrate == 250000:
            config.Timing0=0x01
            config.Timing1=0x1C
        else:
            print(">>bitrate error!")
            return False
        config.Mode=0               #正常模式

        if(initCAN(self.VCI_USBCAN1,0,0,byref(config))!=1):
            print(">>Init CAN1 error\n")
            self.libUSBCAN.VCI_CloseDevice(self.VCI_USBCAN1,0)
            return False

        else:
            print(">>VCI_InitCAN success!\n")


        if(self.libUSBCAN.VCI_StartCAN(self.VCI_USBCAN1,0,0)!=1):
            print(">>Start CAN1 error\n")
            self.libUSBCAN.VCI_CloseDevice(self.VCI_USBCAN1,0)
            return False
        else:
            print(">>VCI_StartCAN success!\n")
        #创建接收线程
        try:
            threading.Thread(target=self.receive_func).start()
            #_thread.start_new_thread(self.receive_func, ())
            print("create thread success!")
        except:
            print("Error:创建接收线程失败")
        return True

if __name__ == '__main__':
    ###获取命令行参数args
    parser = argparse.ArgumentParser()
    ###添加参数
    # argparse.add_argument('--can', type=int, default=0, help='can port')
    parser.add_argument('--bitrate', type=int, default=250000, help='baud rate')
    args = parser.parse_args()

    can_tm = CANTransmitter(args.bitrate)
    while True:
        time.sleep(1)
        can_tm.send_msg(0x123,[0x01,0x02,0x03,0x04,0x05,0x06,0x07,0x08])

