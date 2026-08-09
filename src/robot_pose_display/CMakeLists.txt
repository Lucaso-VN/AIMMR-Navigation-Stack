Cmake_minimum_required(VERSION 3.8)
project(robot_pose_display)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclpy REQUIRED)
find_package(tf2_ros REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(rosidl_default_generators REQUIRED)    # generate message

# Create message from file .msg
rosidl_generate_interfaces(${PROJECT_NAME}
    "msg/RobotPose.msg"
)

# declare dependencies for ament
ament_python_install_package(${PROJECT_NAME})

# Export dependencies
ament_export_dependencies(
    rclpy
    tf2_ros
    geometry_msgs
    rosidl_default_runtime
)

# Generate package
ament_package()
