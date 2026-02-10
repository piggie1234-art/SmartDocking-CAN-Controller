import sys
import os

# 获取当前文件的绝对路径
current_script_path = os.path.abspath(__file__)

# 获取当前文件的父目录的父目录，即 'grandparent' 目录
grandparent_dir = os.path.dirname(os.path.dirname(current_script_path))

# 将 'grandparent' 目录添加到 sys.path
sys.path.append(grandparent_dir)
from CAN.pythoncan import PythonCAN
#from CAN.pythoncan import PythonCAN
import yaml
from easydict import EasyDict as edict

UPCONTROL_CONNECTED = False

class StateMaintainer:
    def __init__(self,dict):
        self._state_dict = dict
    
    def check_state(self,name,data):
        if self._state_dict[name]["data"] == data:
            return True
        else:
            return False
    def set_state(self,name,data):
        self._state_dict[name]["data"] = data
    
    def get_state(self,name):
        return self._state_dict[name]["data"]

class HeartbeatStateMaintainer:
    def __init__(self):
        pass

    def check_state(self):
        return self._connected
    def set_state(self):
        self._connected = True
    def get_state(self):
        return self._connected
    


class UpcontrolInfo:
    def __init__(self,config):
        self.config = config
        self.can_info = config.CANInfo
        self.callbacks = {}
        self.upward_info = {}
        self.downward_info = {}
        self._connected = False

        self.load_downward_names(config.CANInfo)
        self.load_upward_names(config.CANInfo)
        self.can = PythonCAN(config.CANInfo)

        self.control_state = StateMaintainer(self.downward_info)
        self.uploader_state = StateMaintainer(self.upward_info)

        self.can.add_listener_callback(self.on_message_received)
        self.can.start()
    
    def load_upward_names(self,config):
        for name in config.upward_data_info:
            self.upward_info[name] = config.upward_data_info[name]

    def load_downward_names(self,config):
        for name in config.downward_control_info:
            self.downward_info[name] = config.downward_control_info[name]

    def regist_callbacks(self,names,callbacks):
        for name,callback in zip(names,callbacks):
            self.callbacks[name] = callback


    def on_message_received(self,msg):

        #若不是扩展帧，目标设备不是插拔机构、源设备不是上控制器，则返回
        if not msg.is_extended_id:
            return
        if not ((msg.arbitration_id >> 8) & 0xff) == 0x41:
            return
        if not (msg.arbitration_id & 0xff) == 0x21:
            return
        

        ##判断心跳帧：收到心跳帧后，发送心跳帧
        if (msg.arbitration_id >> 16 == 0x18CC) and (msg.data[:8] == b'\xAA\xBB\x00\x00\x00\x00\x00\x00'):
            self._connected = True
            self.can.send(0x18CC2141,b'\xAA\xBB\x00\x00\x00\x00\x00')
        
        ##判断是否为控制指令,若不是则返回
        if not (msg.arbitration_id >> 16 == 0x0C0E):
            return
        
        ##判断数据长度是否正确
        if len(msg.data) < 5:
            return
        # 上电控制指令
        if msg.data[:4] == b'\x00\x00\x00\x51':
            electric_control = msg.data[4]
            if not self.control_state.check_state("electric_control",electric_control):
                self.callbacks["electric_control"](electric_control)
        # 自检控制指令
        elif msg.data[:4] == b'\x00\x00\x00\x52':
            selfcheck_control = msg.data[4]
            if not self.control_state.check_state("selfcheck_control",selfcheck_control):
                self.callbacks["selfcheck_control"](selfcheck_control)

        # 电机运控控制指令
        elif msg.data[:4] == b'\x00\x00\x00\x53':
            motion_control = msg.data[4:6]
            if not self.control_state.check_state("motion_control",motion_control):
                self.callbacks["motion_control"](motion_control)
        # 插合方式控制指令
        elif msg.data[:4] == b'\x00\x00\x00\x54':
            insert_control = msg.data[4]
            if not self.control_state.check_state("insert_control",insert_control):
                self.callbacks["insert_control"](insert_control)

        # 相机选择控制指令
        elif msg.data[:4] == b'\x00\x00\x00\x55':
            camera_control = msg.data[4]
            if not self.control_state.check_state("camera_control",camera_control):
                self.callbacks["camera_control"](camera_control)
        # 电缸卸载控制指令
        elif msg.data[:4] == b'\x00\x00\x00\x57':
            motor_unload_control = msg.data[4]
            if not self.control_state.check_state("motor_unload_control",motor_unload_control):
                self.callbacks["motor_unload_control"](motor_unload_control)


        # 电缸拔出控制指令
        elif msg.data[:4] == b'\x00\x00\x00\x58':
            extract_control = msg.data[4]
            if not self.control_state.check_state("extract_control",extract_control):
                self.callbacks["extract_control"](extract_control)

        # led控制指令
        elif msg.data[:4] == b'\x00\x00\x00\x59':
            led_control = msg.data[4]
            if not self.control_state.check_state("led_control",led_control):
                self.callbacks["led_control"](led_control)

if __name__ == "__main__":
    
    with open("configs/config.yaml", "r") as f:
        config = yaml.load(f)
    config = edict(config)
    upcontrol_info = UpcontrolInfo(config)
   