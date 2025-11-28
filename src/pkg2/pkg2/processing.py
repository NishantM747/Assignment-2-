import rclpy 
from rclpy.node import Node
from std_msgs.msg import String,Float32,Int32
from messages.msg import Odo

class Processor(Node):
    def __init__(self):
        super().__init__('processor')
        self.odo_subscription = self.create_subscription(Odo,'odometer_reading',self.odo_callback,10)
        self.odo_subscription
        self.x =0.0
        self.y = 0.0
        self.z = 0.0
        self.rad = 0.0
    def odo_callback(self, msg):
        vx = msg.v.x
        vy = msg.v.y    
        vz = msg.v.z
        omega = msg.omega

        self.process_data(vx,vy,vz,omega)

    def process_data(self, vx, vy, vz, omega):
        dt = 1.0  # assuming 1 second intervals
        self.x += vx * dt
        self.y += vy * dt
        self.z += vz * dt
        self.rad += omega * dt

        self.get_logger().info(f'Position -> x: {self.x:.2f}, y: {self.y:.2f}, z: {self.z:.2f}, Orientation: {self.rad:.2f} rad')
        v = (vx**2 + vy**2 + vz**2)**0.5
        if v >= 3 * (3**0.5):
            self.get_logger().warn('High Speed Alert! Current Speed: {:.2f} m/s'.format(v))
def main():
    rclpy.init()
    processor_node = Processor()
    rclpy.spin(processor_node)
if __name__ == '__main__':
    main()
          
