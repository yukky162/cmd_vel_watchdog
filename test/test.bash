#!/bin/bash
# SPDX-FileCopyrightText: 2026 Yukine Higuchi
# SPDX-License-Identifier: BSD-3-Clause

set -e

ws_base=~
if [ "$1" != "" ]; then
  ws_base="$1"
fi

pkg_dir="$ws_base/ros2_ws/src/cmd_vel_watchdog"
ws_dir="$ws_base/ros2_ws"

# 1. ロジック単体テスト
PYTHONPATH="$pkg_dir:$PYTHONPATH" python3 -m unittest discover -s "$pkg_dir/test" -p "test_*.py" -v

# 2. ROS 2 ワークスペースのビルド
cd "$ws_dir"
source /opt/ros/jazzy/setup.bash
colcon build --packages-select cmd_vel_watchdog
source "$ws_dir/install/setup.bash"

# 3. launch 起動とトピック確認（タイムアウト付きで終了）
timeout 10 ros2 launch cmd_vel_watchdog watchdog.launch.py > /tmp/watchdog.log 2>&1 &
launch_pid=$!

sleep 3
topics=$(ros2 topic list || true)
echo "$topics"

kill "$launch_pid" 2>/dev/null || true
wait "$launch_pid" 2>/dev/null || true

cat /tmp/watchdog.log
echo "$topics" | grep -q "/cmd_vel_safe"
echo "$topics" | grep -q "/watchdog_active"
