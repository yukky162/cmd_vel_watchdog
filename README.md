# cmd_vel_watchdog

![test](https://github.com/yukky162/cmd_vel_watchdog/actions/workflows/test.yml/badge.svg)

ROS 2 向けの速度指令ウォッチドッグおよびスルーレート制限ノードです。`/cmd_vel` の入力が一定時間途絶えた場合にゼロ速度へフェイルセーフ遷移し、急激な加減速を制限した指令を `/cmd_vel_safe` へ出力します。

## 動作環境

- OS: Ubuntu 24.04 LTS
- ROS 2 ディストリビューション: Jazzy Jalisco
- 追加の外部 Python ライブラリ: なし（`rclpy`, `geometry_msgs`, `std_msgs` を使用）

## ビルドと起動

ROS 2 ワークスペースの `src` 配下に配置してビルドします。

```bash
$ mkdir -p ~/ros2_ws/src
$cd ~/ros2_ws/src$ git clone [https://github.com/yukky162/cmd_vel_watchdog.git](https://github.com/yukky162/cmd_vel_watchdog.git)
$ cd ~/ros2_ws
$colcon build --packages-select cmd_vel_watchdog$ source install/setup.bash
