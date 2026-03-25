import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SubscriberWindah(Node):
    def __init__(self):
        super().__init__('subscriber')
        self.sub = self.create_subscription(
		String, 'kabar',
		self.terima_pesan, 10
		)
        self.get_logger().info('Subscriber Windah Siap!')

    def terima_pesan(self, msg: String):
        self.get_logger().info(f'Diterima: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    node = SubscriberWindah()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
