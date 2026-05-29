"""智能体之间的消息信封契约。

复用 memory_system/events/*.jsonl 模板的字段形状，额外强制双时间戳
（data_world_time / real_world_time）。落盘记录 to_record() 保持与既有
事件模板兼容（含 event_type / timestamp / run_mode / trade_lock_usable），
故现有 scripts/replay_simulation.py 的校验逻辑可复用。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from . import LIVE_DATA_STATUS, META_MODE, TRADE_LOCK_USABLE


@dataclass
class Message:
    """一跳编排消息。payload 为符合对应事件 schema 的字段集合。"""

    event_type: str
    source: str
    target: str
    payload: dict[str, Any]
    data_world_time: str
    real_world_time: str
    refs: list[str] = field(default_factory=list)
    run_mode: str = META_MODE
    live_data_status: str = LIVE_DATA_STATUS
    trade_lock_usable: bool = TRADE_LOCK_USABLE

    def to_record(self) -> dict[str, Any]:
        """展平为可落盘 / 可回放的事件记录（与既有事件模板同形）。"""
        record: dict[str, Any] = {
            "event_type": self.event_type,
            # timestamp 锚定真实世界墙钟，保持与既有模板字段兼容。
            "timestamp": self.real_world_time,
            "run_mode": self.run_mode,
            "live_data_status": self.live_data_status,
            "trade_lock_usable": self.trade_lock_usable,
            "data_world_time": self.data_world_time,
            "real_world_time": self.real_world_time,
            "source": self.source,
            "target": self.target,
        }
        if self.refs:
            record["refs"] = list(self.refs)
        # payload 字段铺平到顶层，匹配 memory_system/events 模板形状。
        record.update(self.payload)
        return record
