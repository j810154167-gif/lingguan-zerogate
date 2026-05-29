"""human_igniter：点火 / 修正 / 冻结 / 回滚 / 最终裁决。

model_tier=none —— 人类主权不可被模型替代（红线 + DG-009）。本 stub 只代表
"人类在场"的形式接口：产出 template 点火事件，并在闭环末尾持有 pending_adjudication
终态。它不调用 ModelAdapter（人类不是模型）。
"""

from __future__ import annotations

from typing import Any

from ..message import Message
from .base import Agent


class HumanIgniter(Agent):
    event_type = "human_ignition"

    def build_payload(self, inbox: dict[str, Any]) -> dict[str, Any]:
        return {
            "ignition_text": inbox.get(
                "ignition_text",
                "simulation_only rehearsal ignition; no live data; no trade advice",
            ),
            "human_final_adjudication": True,
        }

    def ignite(self, target: str, ignition_text: str | None = None) -> Message:
        inbox = {"ignition_text": ignition_text} if ignition_text else {}
        msg = self.act(target, inbox)
        # 记入人类生命周期审计（独立私有记忆区）。
        self.memory.remember(
            "ignition_template_used",
            {"ignition_text": msg.payload.get("ignition_text")},
            target_file="human_lifecycle_audit.jsonl",
        )
        return msg

    def await_adjudication(self, run_summary: dict[str, Any]) -> dict[str, Any]:
        """闭环回到人类：终态 pending_adjudication。AI 永不替人类下单/裁决。"""
        data_t, real_t = self.timeline.now()
        return {
            "event_type": "pending_adjudication",
            "run_mode": "META_MODE",
            "live_data_status": "no_live_data",
            "trade_lock_usable": False,
            "data_world_time": data_t,
            "real_world_time": real_t,
            "source": self.name,
            "status": "pending_human_final_adjudication",
            "human_final_adjudication": True,
            "run_summary": run_summary,
            "next_minimum_action": "human review replay report and adjudicate",
        }
