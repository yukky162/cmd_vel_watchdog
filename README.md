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
```

## 使用方法

### 起動

```bash
$ ros2 launch cmd_vel_watchdog watchdog.launch.py
```

パラメータを上書きして起動する例です。

```bash
$ ros2 launch cmd_vel_watchdog watchdog.launch.py timeout_sec:=1.0 max_accel_linear:=1.0
```

ノード単体で起動することもできます。

```bash
$ ros2 run cmd_vel_watchdog watchdog
```

### トピック

| 区分 | トピック名 | 型 | 説明 |
| --- | --- | --- | --- |
| 購読 | `/cmd_vel` | `geometry_msgs/msg/Twist` | 目標速度指令 |
| 配信 | `/cmd_vel_safe` | `geometry_msgs/msg/Twist` | フェイルセーフおよびスルーレート制限後の速度指令 |
| 配信 | `/watchdog_active` | `std_msgs/msg/Bool` | タイムアウトで作動中のとき `true` |

### パラメータ

| パラメータ名 | 型 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `timeout_sec` | `double` | `0.5` | 指令途絶と判定する経過時間 [s] |
| `publish_rate_hz` | `double` | `20.0` | 監視および出力周期 [Hz] |
| `max_accel_linear` | `double` | `2.0` | 並進速度の変化率上限 [m/s^2] |
| `max_accel_angular` | `double` | `4.0` | 角速度の変化率上限 [rad/s^2] |

### 動作確認例

```bash
$ source /opt/ros/jazzy/setup.bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.5}}"
$ ros2 topic echo /watchdog_active --once
```

出力例（指令途絶時）:

```text
data: true
```

## テスト

```bash
$ bash -xv ~/ros2_ws/src/cmd_vel_watchdog/test/test.bash ~
```

## ライセンス

このソフトウェアパッケージは、3条項BSDライセンス（BSD-3-Clause）の下、再頒布および使用が許可されます。

© 2026 Yukine Higuchi
