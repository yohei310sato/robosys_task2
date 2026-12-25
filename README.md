# pomodoro_notifier

作業中・休憩中の状態をトピックで配信する ROS 2 パッケージです。

## 動作環境
- ROS 2 ディストリビューション: Jazzy
- 追加の外部ソフトウェア・Python ライブラリ: なし

## ノードと通信
- **ノード**: `pomodoro_timer`（`timer_node.py`）
- **配信トピック**: `/pomodoro/state`
- **パラメータ**: `work_duration`, `break_duration`
- **サービス**: 必要に応じて記載

## 実行例
`ros2 run pomodoro_notifier pomodoro_timer`
