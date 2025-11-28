import rclpy 
from rclpy.node import Node
from std_msgs.msg import Int32, Float32
from messages.msg import Odo
import random

class OdoPublisher(Node):
    def __init__(self):
        super().__init__('odometer')
        self.publisher_ = self.create_publisher(Odo, 'odometer_reading', 10)
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.id = 1 
        self.vx = 0.0
        self.vy = 0.0
        self.vz = 0.0
        self.omega = 0.0 

    def timer_callback(self):
        self.vx = random.uniform(-4*(3**0.5), 4*(3**0.5))
        self.vy = random.uniform(-4*(3**0.5), 4*(3**0.5))
        self.vz = random.uniform(-4*(3**0.5), 4*(3**0.5))
        self.omega = random.uniform(-2.0,2.0)
        msg = Odo() 
        msg.roverid = self.id
        msg.v.x = self.vx
        msg.v.y = self.vy
        msg.v.z = self.vz   
        msg.omega = self.omega 
        self.publisher_.publish(msg)
def main():
    rclpy.init()
    odo_publisher = OdoPublisher()
    rclpy.spin(odo_publisher)
if __name__ == '__main__':
    main()