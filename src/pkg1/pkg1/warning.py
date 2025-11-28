import rclpy 
from rclpy.node import Node
from std_msgs.msg import String, Float32

class listener (Node):
    def __init__(self):
        super().__init__('warning')
        self.subscription = self.create_subscription(Float32,'battery_level',self.alert,10)
        self.subscription
        self.publisher_= self.create_publisher(String,'warning_level',10)
    def alert(self,msg):
        x = msg.data
        warning_msg = String()
        if x < 20.0:
            warning_msg.data = 'Critical Battery Level at {}%'.format(x)
            self.publisher_.publish(warning_msg)
        elif x < 50.0:
            warning_msg.data = 'Low Battery Level at {}%'.format(x)
            self.publisher_.publish(warning_msg)
        else:
            warning_msg.data = 'Battery Level is Sufficient at {}%'.format(x)
            self.publisher_.publish(warning_msg)

def main():
    rclpy.init()
    listener_node = listener()
    rclpy.spin(listener_node)

if __name__ == '__main__':
    main()

