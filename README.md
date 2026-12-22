# cmd_vel_watchdog

![test](https://github.com/yukky162/cmd_vel_watchdog/actions/workflows/test.yml/badge.svg)

ROS 2 向けの速度指令ウォッチドッグおよびスルーレート制限ノードです。`/cmd_vel` の入力が一定時間途絶えた場合にゼロ速度へフェイルセーフ遷移し、急激な加減速を制限した指令を `/cmd_vel_safe` へ出力します。

## 著作権とライセンス

本ソフトウェアパッケージの著作権は Yukine Higuchi（2026年）に帰属します。3条項BSDライセンス（BSD-3-Clause）の下、再頒布および使用が許可されます。

## 必要なソフトウェア・テスト環境

- OS: Ubuntu 24.04 LTS
- ROS 2 ディストリビューション: Jazzy Jalisco（CI: `ros:jazzy`）
- 追加の外部 Python ライブラリ: なし（`rclpy`, `geometry_msgs`, `std_msgs`）

## ディレクトリ構成

- `cmd_vel_watchdog/watchdog_node.py`: ウォッチドッグおよびスルーレート制限ノード本体
- `launch/watchdog.launch.py`: パラメータ付き起動用 launch ファイル
- `test/test_logic.py`: スルーレート制限の単体テスト
- `test/test.bash`: ビルド・単体テスト・launch 起動確認スクリプト
- `.github/workflows/test.yml`: GitHub Actions ワークフロー

## インストールとビルド

```bash
$ mkdir -p ~/ros2_ws/src
$ cd ~/ros2_ws/src
$ git clone [https://github.com/yukky162/cmd_vel_watchdog.git](https://github.com/yukky162/cmd_vel_watchdog.git)
$ cd ~/ros2_ws
$ source /opt/ros/jazzy/setup.bash
$ colcon build --packages-select cmd_vel_watchdog
$ source install/setup.bash
