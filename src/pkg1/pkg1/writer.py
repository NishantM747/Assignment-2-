import rclpy 
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class Battery(Node):
        def __init__(self):
                super().__init__('batterylevel')
                self.publisher_= self.create_publisher(Float32,'battery_level',10)
                self.timer = self.create_timer(1, self.send)
                self.i = float(100)
        def send(self):
                self.i = random.uniform(0.0, 100.0)
                msg = Float32()
                msg.data = self.i
                self.publisher_.publish(msg)

def main():
                rclpy.init()
                battery = Battery()
                rclpy.spin(battery)

if __name__== '__main__':
	main()
