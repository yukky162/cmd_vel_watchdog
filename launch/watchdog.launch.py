# SPDX-FileCopyrightText: 2026 Yukine Higuchi
# SPDX-License-Identifier: BSD-3-Clause

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    watchdog = Node(
        package='cmd_vel_watchdog',
        executable='watchdog',
        output='screen',
        parameters=[{
            'timeout_sec': 0.5,
            'publish_rate_hz': 20.0,
            'max_accel_linear': 2.0,
            'max_accel_angular': 4.0,
        }],
    )
    return LaunchDescription([watchdog])
