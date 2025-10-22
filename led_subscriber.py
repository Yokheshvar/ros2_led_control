import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class LEDSubscriber(Node):
    def __init__(self):
        super().__init__('led_subscriber')
        self.subscription = self.create_subscription(String, 'led_command', self.listener_callback, 10)
        self.led_state = False

    def listener_callback(self, msg):
        if msg.data == 'ON':
            self.led_state = True
        elif msg.data == 'OFF':
            self.led_state = False
        self.get_logger().info(f'💡 LED State: {"ON" if self.led_state else "OFF"}')

def main(args=None):
    rclpy.init(args=args)
    node = LEDSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
