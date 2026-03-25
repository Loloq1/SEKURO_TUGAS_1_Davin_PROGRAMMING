import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Kelasking(Node):
    def __init__(self):
        super().__init__('publisher')
        self.pub = self.create_publisher(String, 'kabar', 10)
        self.timer = self.create_timer(1.0, self.kirim_pesan)
        self.counter = 0
        self.get_logger().info('Broadcast otw aktif!')

    def kirim_pesan(self):
        msg = String()
        msg.data = f'Halo ges! Pesan ke-{self.counter}'
        self.pub.publish(msg)
        self.get_logger().info(f'Mengirim: "{msg.data}"')
        self.counter += 1

def main(args=None):
    rclpy.init(args=args)
    node = Kelasking()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
