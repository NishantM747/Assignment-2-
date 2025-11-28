import rclpy 
from rclpy.node import Node
from std_msgs.msg import String 

class Writer(Node):
        def __init__(self):
                super().__init__('reciever')
                self.subscription = self.create_subscription(String,'warning_level',self.write,10)
                self.subscription
        def write(self,msg):
                x = msg.data
                self.get_logger().info(f'{x}')
def main():
        rclpy.init()
        writer = Writer()
        rclpy.spin(writer)
if __name__ == '__main__':
        main()
