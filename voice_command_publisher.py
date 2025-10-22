import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import random
import time

class VoiceCommandPublisher(Node):
    def __init__(self):
        super().__init__('voice_command_publisher')
        self.publisher_ = self.create_publisher(String, 'led_command', 10)
        self.timer = self.create_timer(2.0, self.publish_command)
        self.commands = ['ON', 'OFF']

    def publish_command(self):
        cmd = random.choice(self.commands)
        msg = String()
        msg.data = cmd
        self.publisher_.publish(msg)
        self.get_logger().info(f'🗣 Voice Command: {cmd}')

def main(args=None):
    rclpy.init(args=args)
    node = VoiceCommandPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
