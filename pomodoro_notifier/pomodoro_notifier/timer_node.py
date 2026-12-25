# Copyright 2026 Yohei Sato
# SPDX-License-Identifier: BSD-3-Clause
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class PomodoroTimerNode(Node):
    """Publish Pomodoro phase and remaining seconds."""

    def __init__(self) -> None:
        super().__init__('pomodoro_timer')
        self.declare_parameter('work_seconds', 1500)
        self.declare_parameter('break_seconds', 300)
        self.declare_parameter('tick_seconds', 1.0)

        self.work_seconds = int(self.get_parameter('work_seconds').value)
        self.break_seconds = int(self.get_parameter('break_seconds').value)
        tick_seconds = float(self.get_parameter('tick_seconds').value)

        self.phase = 'work'
        self.remaining = self.work_seconds
        self.publisher_ = self.create_publisher(String, 'pomodoro_status', 10)
        self.timer = self.create_timer(tick_seconds, self._on_tick)

    def _on_tick(self) -> None:
        msg = String()
        msg.data = f'{self.phase}:{self.remaining}'
        self.publisher_.publish(msg)

        if self.remaining > 0:
            self.remaining -= 1
            return

        if self.phase == 'work':
            self.phase = 'break'
            self.remaining = self.break_seconds
        else:
            self.phase = 'work'
            self.remaining = self.work_seconds


def main(args=None) -> None:
    rclpy.init(args=args)
    node = PomodoroTimerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
