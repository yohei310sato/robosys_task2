# pomodoro_notifier

作業中・休憩中の状態をトピックで配信する ROS 2 パッケージです。

## 動作環境
- ROS 2 ディストリビューション: Jazzy（実際に確認した名前に変更）
- 追加の外部ソフトウェア・Python ライブラリ: なし

## ノードと通信
- **ノード**: `pomodoro_timer`（`timer_node.py`）
- **配信トピック**: （例: `/pomodoro/state` — 作業中・休憩中などの状態）
- **パラメータ**: （例: `work_duration`, `break_duration` — タイマー間隔）
- **サービス**: （例: `/pomodoro/pause`, `/pomodoro/reset` — 実装している場合のみ記載）

## 実行例
```bash
ros2 run pomodoro_notifier pomodoro_timer

### `test/test_timer_params.py` のたたき台

`timer_node.py` のクラス名やパラメータ名に合わせて調整してから使ってください[cite: 4, 8]。

```python
import pytest


@pytest.mark.parametrize('work_sec,break_sec', [(1, 1), (2, 1)])
def test_timer_intervals_valid(work_sec, break_sec):
    assert work_sec > 0
    assert break_sec > 0
