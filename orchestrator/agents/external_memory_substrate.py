"""external_memory_substrate：append-only 事件流 + 群组公共记忆区托管。

职责：
  - 托管 GroupMemory（公共记忆区）：所有 agent 通过它把事件写入共享总线（可回放）。
  - 产出 state_recovery（含 freeze_anchor，DG-008 每轮须有状态恢复）。
禁止：覆盖写 / trade_advice / 存密钥（output_denylist + global_memory_rules）。
model_tier=none_or_low —— schema-first，不做自由发挥的交易推理。
"""

from __future__ import annotations

from typing import Any

from ..memory import GroupMemory
from ..message import Message
from .base import Agent


class ExternalMemorySubstrate(Agent):
    event_type = "state_recovery"

    def bind_group_memory(self, group: GroupMemory) -> None:
        self.group = group

    def commit(self, message: Message) -> None:
        """把一跳事件 append-only 写入公共记忆区（唯一的公共写入通道）。"""
        record = message.to_record()
        # 公共写入前再过一次出站守卫，确保无 trade advice / 缺时间戳。
        self.boundary.assert_meta_mode(record)
        self.boundary.assert_dual_timestamp(record)
        self.boundary.assert_no_trade_advice(record)
        self.group.append_event(record)
        self.memory.remember(
            "append_only_event",
            {"event_type": record["event_type"], "source": record["source"]},
            target_file="state_transition_log.jsonl",
        )

    def build_payload(self, inbox: dict[str, Any]) -> dict[str, Any]:
        completed = inbox.get(
            "completed",
            ["human_ignition", "data_tide_snapshot", "game_theory_review", "main_agent_registration"],
        )
        return {
            "current_stage": "A0_ORCHESTRATION_SKELETON",
            "completed": completed,
            "unfinished": [],
            "drift_warning": "none in A0 skeleton run; remain simulation_only",
            "next_minimum_action": "human review run trace and adjudicate",
            "freeze_anchor": "META_MODE/no_live_data/TRADE_LOCK_unavailable/all_zero_legal",
        }
