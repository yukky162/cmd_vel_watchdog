#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Yukine Higuchi
# SPDX-License-Identifier: BSD-3-Clause

from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool


def slew_limit(current: float, target: float, max_delta: float) -> float:
    delta = target - current
    if delta > max_delta:
        return current + max_delta
    if delta < -max_delta:
        return current - max_delta
    return target


class CmdVelWatchdog(Node):
    def __init__(self):
        super().__init__('cmd_vel_watchdog')

        self.declare_parameter('timeout_sec', 0.5)
        self.declare_parameter('publish_rate_hz', 20.0)
        self.declare_parameter('max_accel_linear', 2.0)
        self.declare_parameter('max_accel_angular', 4.0)

        self.timeout_sec = float(self.get_parameter('timeout_sec').value)
        rate_hz = max(1.0, float(self.get_parameter('publish_rate_hz').value))
        self.max_accel_lin = float(self.get_parameter('max_accel_linear').value)
        self.max_accel_ang = float(self.get_parameter('max_accel_angular').value)
        self.dt = 1.0 / rate_hz

        self.target_cmd = Twist()
        self.current_cmd = Twist()
        self.last_cmd_time = None

        self.sub = self.create_subscription(Twist, 'cmd_vel', self.on_cmd_vel, 10)
        self.pub_safe = self.create_publisher(Twist, 'cmd_vel_safe', 10)
        self.pub_active = self.create_publisher(Bool, 'watchdog_active', 10)

        self.timer = self.create_timer(self.dt, self.on_timer)

    def on_cmd_vel(self, msg: Twist):
        self.target_cmd = msg
        self.last_cmd_time = self.get_clock().now()

    def is_timed_out(self, now_sec: float) -> bool:
        if self.last_cmd_time is None:
            return True
        last_sec = self.last_cmd_time.nanoseconds * 1e-9
        return (now_sec - last_sec) > self.timeout_sec

    def step_command(self, timed_out: bool) -> Twist:
        desired = Twist() if timed_out else self.target_cmd
        max_d_lin = self.max_accel_lin * self.dt
        max_d_ang = self.max_accel_ang * self.dt

        out = Twist()
        out.linear.x = slew_limit(self.current_cmd.linear.x, desired.linear.x, max_d_lin)
        out.linear.y = slew_limit(self.current_cmd.linear.y, desired.linear.y, max_d_lin)
        out.angular.z = slew_limit(self.current_cmd.angular.z, desired.angular.z, max_d_ang)

        self.current_cmd = out
        return out

    def on_timer(self):
        now_sec = self.get_clock().now().nanoseconds * 1e-9
        timed_out = self.is_timed_out(now_sec)

        out = self.step_command(timed_out)
        self.pub_safe.publish(out)

        active_msg = Bool()
        active_msg.data = timed_out
        self.pub_active.publish(active_msg)


def main(args=None):
    rclpy.init(args=args)
    node = CmdVelWatchdog()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
