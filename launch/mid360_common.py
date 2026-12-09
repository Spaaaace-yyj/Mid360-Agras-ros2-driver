import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def build(default_xfer, default_rviz):
    arguments = [
        ("lidar_ip", "192.168.1.10"),
        ("host_ip", "192.168.1.20"),
        ("fov_start", "0"),
        ("fov_stop", "360"),
        ("xfer_format", default_xfer),
        ("publish_freq", "10.0"),
        ("frame_id", "livox_frame"),
        ("rviz", default_rviz),
        ("auto_sampling", "true"),
        ("configure_dest", "false"),
        ("publish_fill", "false"),
        ("standby_on_exit", "true"),
        ("max_range", "80.0"),
        ("line_num", "4"),
    ]

    def setup(context, *args, **kwargs):
        share = get_package_share_directory("mid360_agras_driver")

        def text(name):
            return LaunchConfiguration(name).perform(context)

        def flag(name):
            return text(name).lower() == "true"

        params = {
            "lidar_ip": text("lidar_ip"),
            "host_ip": text("host_ip"),
            "fov_start": int(text("fov_start")),
            "fov_stop": int(text("fov_stop")),
            "xfer_format": int(text("xfer_format")),
            "publish_freq": float(text("publish_freq")),
            "frame_id": text("frame_id"),
            "auto_sampling": flag("auto_sampling"),
            "configure_dest": flag("configure_dest"),
            "publish_fill": flag("publish_fill"),
            "standby_on_exit": flag("standby_on_exit"),
            "max_range": float(text("max_range")),
            "line_num": int(text("line_num")),
        }
        actions = [
            Node(
                package="mid360_agras_driver",
                executable="mid360_agras_driver_node",
                name="mid360_agras_driver",
                output="screen",
                parameters=[os.path.join(share, "config", "MID360_agras.yaml"), params],
            )
        ]
        if flag("rviz"):
            actions.append(
                Node(
                    package="rviz2",
                    executable="rviz2",
                    name="rviz2",
                    output="screen",
                    arguments=["-d", os.path.join(share, "rviz", "mid360.rviz")],
                )
            )
        return actions

    return LaunchDescription(
        [DeclareLaunchArgument(name, default_value=value) for name, value in arguments]
        + [OpaqueFunction(function=setup)]
    )
