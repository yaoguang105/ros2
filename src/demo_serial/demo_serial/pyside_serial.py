import sys
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int8, Float32
from PySide6.QtWidgets import QApplication, QDialog
from .seria import Ui_Dialog

class MotorNode(Node):
    def __init__(self):
        super().__init__("motor_control")
       
        self.pub_switch = self.create_publisher(Int8, "/cmd_led_switch", 10)
      
        self.pub_bright = self.create_publisher(Float32, "/cmd_led_brightness", 10)

    # 发送开关
    def send_switch(self, val: int):
        self.pub_switch.publish(Int8(data=val))
        self.get_logger().info(f"发送LED开关: {val}")

    # 发送亮度
    def send_bright(self, val: float):
        self.pub_bright.publish(Float32(data=val))
        self.get_logger().info(f"发送LED亮度: {val}")

class MainWindow(QDialog, Ui_Dialog):
    def __init__(self, node):
        super().__init__()
        self.setupUi(self)
        self.node = node

        self.btn_on.clicked.connect(lambda: self.node.send_switch(1))    # 开灯
        self.btn_off.clicked.connect(lambda: self.node.send_switch(0))   # 关灯
        self.btn_rev.clicked.connect(lambda: self.node.send_switch(2))  # 反转

        self.horizontalSlider.valueChanged.connect(lambda v: self.node.send_bright(float(v)))

def main():
    rclpy.init()
    app = QApplication(sys.argv)
    node = MotorNode()
    win = MainWindow(node)
    win.show()
    sys.exit(app.exec())
    rclpy.shutdown()
