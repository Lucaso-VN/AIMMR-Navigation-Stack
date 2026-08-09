from setuptools import setup

package_name = 'robot_pose_display'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/robot_pose_display/msg', ['msg/RobotPose.msg']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            # Add this line to register your node as an executable
            'robot_pose_display = robot_pose_display.robot_pose_display:main',
        ],
    },
)
