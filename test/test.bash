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

# 1. ROS 2 環境を読み込んでからビルド
cd "$ws_dir"
source /opt/ros/jazzy/setup.bash
colcon build --packages-select cmd_vel_watchdog
source "$ws_dir/install/setup.bash"

# 2. ロジック単体テスト（geometry_msgs が読める状態で実行）
PYTHONPATH="$pkg_dir:$PYTHONPATH" python3 -m unittest "$pkg_dir/test/test_logic.py" -v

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
