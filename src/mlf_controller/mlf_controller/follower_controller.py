import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist
from tf2_ros import Buffer, TransformListener
import math

class Follower(Node):

    def __init__(self, follower, leader):
        super().__init__(f'{follower}_follower')

        self.follower = follower
        self.leader = leader

        self.publisher = self.create_publisher(
            Twist,
            f'/{follower}/cmd_vel',
            10
        )

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.timer = self.create_timer(0.1, self.control_loop)

        self.safe_distance = 1.5

    def control_loop(self):
        try:
            t = self.tf_buffer.lookup_transform(
                self.follower,
                self.leader,
                rclpy.time.Time()
            )

            dx = t.transform.translation.x
            dy = t.transform.translation.y

            distance = math.sqrt(dx*dx + dy*dy)
            angle = math.atan2(dy, dx)

            msg = Twist()
            msg.linear.x = 1.5 * (distance - self.safe_distance)
            msg.angular.z = 4.0 * angle

            self.publisher.publish(msg)

        except Exception:
            pass

def main():
    rclpy.init()

    node1 = Follower('turtle2', 'turtle1')
    node2 = Follower('turtle3', 'turtle2')

    executor = rclpy.executors.MultiThreadedExecutor()
    executor.add_node(node1)
    executor.add_node(node2)

    executor.spin()
    rclpy.shutdown()
