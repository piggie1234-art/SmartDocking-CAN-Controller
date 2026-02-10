import cv2
import numpy as np
import time
from queue import Queue
import threading
class ImageReader:
    def __init__(self) -> None:

        self.rtsp = 'rtsp://192.168.1.40:554/user=admin&password=&channel=1&stream=0.sdp?'
        self.cap = None
        self.retry_count = 3
        self.stop_flag = True
        self.frame_queue = Queue(maxsize=2)
        self.callback = None
    def add_callback(self, callback):
        self.callback = callback

    def load_stream_thread(self):
        try:
            for i in range(self.retry_count):
                time.sleep(20)
                #self.cap = cv2.VideoCapture(self.rtsp, cv2.CAP_GSTREAMER)
                #self.cap = cv2.VideoCapture(self.gstreamer_pipeline_string, cv2.CAP_GSTREAMER)
                self.cap = cv2.VideoCapture(self.rtsp)
                if self.cap.isOpened():
                    break
                
            if not self.cap.isOpened():
                print("camera open failed.")
                return
                ##camlog.warning('Camera connect failed, rtsp:{}'.format(self.rtsp))
            while not self.stop_flag:
                #time.sleep(0.05)
                if self.cap is not None:
                    try:
                        ret, frame = self.cap.read()
                        if ret:
                            if self.frame_queue.full():
                                img = self.frame_queue.get()
                                if self.callback:
                                    self.callback(img)
                            self.frame_queue.put(frame)
                        else:
                            print('ret:', ret)
                            break
                    except Exception as e:
                        print(e)
                        break
        finally:
            if self.cap is not None:
                self.cap.release()
                self.cap = None
            print('load_stream_thread exit')

    def start(self):

        self.stop_flag = False
        threading.Thread(target=self.load_stream_thread).start()
    
    def stop(self):
        self.stop_flag = True
    