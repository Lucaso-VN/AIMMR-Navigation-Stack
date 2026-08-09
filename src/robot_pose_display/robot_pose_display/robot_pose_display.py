import rclpy
from rclpy.node import Node
from tf2_ros import TransformException
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener 
from geometry_msgs.msg import TransformStamped
from robot_pose_display.msg import RobotPose
import math

class RobotPoseDisplay(Node):
    def __init__(self):
        super().__init__('robot_pose_display')

        # TF2 Listener
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        # Publish for RobotPose
        self.pose_pubisher = self.create_publisher(
            RobotPose,      # Mesage Type
            '/robot_pose_message',  # Topic name
            10
        )

        # Update pose with frequency is 10 Hz
        self.timer = self.create_timer(0.1, self.display_pose)

    def display_pose(self):
        try:
            # take transform from 'map' to 'base_link'
            transform: TransformStamped = self.tf_buffer.lookup_transform(
                'map',
                'base_link',
                rclpy.time.Time()
            )

            # extract x, y
            x = transform.transform.translation.x
            y = transform.transform.translation.y

            # convert quaternion to yaw angle
            q = transform.transform.rotation
            # quaternion -> yaw
            siny_cosp = 2.0 * (q.w * q.z + q.x * q.y)
            cosy_cosp = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
            yaw = math.atan2(siny_cosp, cosy_cosp)

            # Publish to topic
            pose_msg = RobotPose()
            pose_msg.x = x
            pose_msg.y = y
            pose_msg.yaw = yaw
            self.pose_publisher.publish(pose_msg)   # Publish


            # print or publish info
            self.get_logger().info(
                f'Robot Position: x={x:.3f}m, y={y:.3f}m, yaw={math.degrees(yaw):.3f}°',
                throttle_duration_sec=1 # 1 Hz log limit
            )

        except TransformException as ex:
            self.get_logger().warn(f'can not take transform: {ex}')

def main(args=None):
    rclpy.init(args=args)
    node = RobotPoseDisplay()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()



