import rclpy
from rclpy.node import Node
from rclpy.executors import MultiThreadedExecutor

from turtlesim.msg import Pose
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster
from tf_transformations import quaternion_from_euler


class TurtleTFBroadcaster(Node):

    def __init__(self, turtle_name):
        super().__init__(f'{turtle_name}_tf_broadcaster')

        self.turtle_name = turtle_name
        self.tf_broadcaster = TransformBroadcaster(self)

        # IMPORTANT: keep subscription reference
        self.subscription = self.create_subscription(
            Pose,
            f'/{turtle_name}/pose',
            self.pose_callback,
            10
        )

    def pose_callback(self, msg):
        t = TransformStamped()

        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'world'
        t.child_frame_id = self.turtle_name

        t.transform.translation.x = msg.x
        t.transform.translation.y = msg.y
        t.transform.translation.z = 0.0

        q = quaternion_from_euler(0, 0, msg.theta)
        t.transform.rotation.x = q[0]
        t.transform.rotation.y = q[1]
        t.transform.rotation.z = q[2]
        t.transform.rotation.w = q[3]

        self.tf_broadcaster.sendTransform(t)


def main():
    rclpy.init()

    turtles = ['turtle1', 'turtle2', 'turtle3']
    nodes = [TurtleTFBroadcaster(t) for t in turtles]

    executor = MultiThreadedExecutor()
    for node in nodes:
        executor.add_node(node)

    executor.spin()

    rclpy.shutdown()
