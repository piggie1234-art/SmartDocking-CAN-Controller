# SmartDocking-CAN-Controller (智能插合CAN控制系统)

## 项目简介
本项目是一个基于 Python 和 PySide6 开发的工业控制终端，专门用于通过 CAN 总线远程控制多轴运动平台及插合机构。系统集成了实时视频监控、电机精准运动控制（X/Y/Z轴）、电缸卸载与拔出控制、以及 LED 亮度调节等功能。

该项目特别适用于船舶或航空设备中的“背驼位”、“左弦侧”、“右弦侧”等多个工位的协同作业控制。

## 主要功能
- **CAN 总线通讯**：基于 ZLG USBCAN 接口卡，实现稳定的扩展帧数据收发。
- **多轴运动控制**：支持 X、Y、Z 三轴的实时速度控制、位置调节及急停功能。
- **视觉监控**：集成多路摄像头视频流实时显示，支持标志物识别状态反馈。
- **机构控制**：
  - 插合机构的自动与手动模式切换。
  - 电缸的卸载与拔出控制。
  - 核心电气状态、自检状态及电机状态的实时监测。
- **辅助功能**：支持不同工位（背驼/左舷/右舷）的 LED 亮度调节及机位选择。
- **配置驱动**：通过 YAML 文件动态加载系统参数，支持灵活配置。

## 文件结构说明
- `main.py`: 程序主入口，处理 UI 交互逻辑与多线程控制。
- `CANTransmitter.py`: CAN 通讯核心模块，负责与底层硬件（ControlCAN.dll）交互。
- `UpcontrolInfo.py`: 状态维护模块，处理控制指令的下发与反馈解析。
- `ImageReader.py`: 视频流读取模块，支持 OpenCV 图像处理。
- `Ui_untitled.py`: 由 Qt Designer 生成的界面 UI 定义。
- `config/config.yaml`: 系统的硬件与业务参数配置文件。
- `icons/`: 包含界面所需的各种控制按钮图标。

## 环境要求
- **操作系统**: Windows (需使用 `ControlCAN.dll`)
- **Python 版本**: 3.8+
- **依赖库**:
  - `PySide6`: 用于构建 GUI 界面。
  - `opencv-python`: 用于视频流处理。
  - `pyyaml`: 用于读取配置文件。
  - `easydict`: 用于简化字典访问。
  - `numpy`: 用于图像数组处理。

## 快速开始
1. **安装依赖**:
   ```bash
   pip install pyside6 opencv-python pyyaml easydict numpy
   ```
2. **硬件连接**:
   - 确保 USBCAN 适配器已连接到电脑。
   - 确保 `ControlCAN.dll` 位于项目根目录下。
3. **运行程序**:
   ```bash
   python main.py
   ```

## 注意事项
- 请在 `config/config.yaml` 中根据实际硬件连接情况修改波特率（默认为 250kbps）和设备 ID。
- 本系统依赖扩展帧通讯，请确保总线上的从机设备遵循相应的通讯协议。
