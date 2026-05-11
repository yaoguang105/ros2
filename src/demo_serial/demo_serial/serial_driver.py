import rclpy
from rclpy.node import Node
from std_msgs.msg import Int8, Float32, Bool
import serial

HEADER = bytes([0x5A, 0xA5])

class SerialDriver(Node):
    def __init__(self):
        super().__init__("serial_driver")
        self.get_logger().info("串口启动")
        
        self.ser = serial.Serial("/dev/ttyUSB0", 115200, timeout=0.01)
        self.recv_buffer = bytearray()  
 
        self.sub_switch = self.create_subscription(Int8, "cmd_led_switch", self.switch_cb, 10)
        self.sub_bright = self.create_subscription(Float32, "cmd_led_brightness", self.bright_cb, 10)
       
        self.pub_gpio = self.create_publisher(Bool, "gpio_state", 10)

 
        self.cmd_switch = 0
        self.cmd_bright = 0

    def switch_cb(self, msg):
        self.cmd_switch = msg.data
        self.send_down_frame(0x01, bytes([self.cmd_switch]))
    def bright_cb(self, msg):
        self.cmd_bright = int(msg.data) 
        self.send_down_frame(0x02, bytes([self.cmd_bright]))
 
    def send_down_frame(self, cmd, data):
        frame = HEADER + bytes([cmd]) + data
        checksum = sum(frame) % 256
        frame += bytes([checksum])
        self.ser.write(frame)
        self.get_logger().info(f"下发帧: {frame.hex()}")
                               
def main():
    rclpy.init()
    node = SerialDriver()
    rclpy.spin(node)
    node.ser.close()
    rclpy.shutdown()