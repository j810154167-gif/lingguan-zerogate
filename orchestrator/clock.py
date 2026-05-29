"""时间线映射：数据世界时间 <-> 真实世界时间（CLAUDE.md 四元之"时间"）。

每个编排事件都同时携带两个时间戳：
  - data_world_time：数据世界锚点。锚定交易所时钟。A0 为 template/模拟锚点。
  - real_world_time：真实世界墙钟（事件实际产生时刻）。

A0 用"恒等 + 偏移"映射占位，但接口完备：Phase B 喂入历史/真实数据时，
把 anchor 换成历史回放锚点即可，无需改动编排骨架。

抗体 #3：四元计算缺时间维度则拒绝出残差 —— 故所有事件信封强制含双时间戳，
缺失由 boundary 守卫拒绝。
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone


def _parse(ts: str) -> datetime:
    return datetime.fromisoformat(ts)


class Timeline:
    """数据世界 <-> 真实世界 双向时间映射。

    映射关系（A0 线性占位）：
        data_world_time = real_world_time + offset
        real_world_time = data_world_time - offset
    offset 由 (data_anchor - real_anchor) 决定，默认 0（恒等映射）。
    """

    def __init__(self, data_anchor: str | None = None, real_anchor: str | None = None):
        # 默认锚点：恒等映射（数据世界时钟 == 真实世界墙钟）。
        now = datetime.now(timezone.utc).astimezone()
        self.real_anchor = _parse(real_anchor) if real_anchor else now
        self.data_anchor = _parse(data_anchor) if data_anchor else self.real_anchor
        self.offset: timedelta = self.data_anchor - self.real_anchor

    def map_real_to_data(self, real_world_time: str) -> str:
        return (_parse(real_world_time) + self.offset).isoformat()

    def map_data_to_real(self, data_world_time: str) -> str:
        return (_parse(data_world_time) - self.offset).isoformat()

    def now(self) -> tuple[str, str]:
        """返回 (data_world_time, real_world_time) 双时间戳。"""
        real = datetime.now(timezone.utc).astimezone().isoformat()
        data = self.map_real_to_data(real)
        return data, real
