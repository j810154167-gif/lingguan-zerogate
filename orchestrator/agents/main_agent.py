"""main_agent：受宪法授权的博弈裁判 + 注册节点。

窄输入闸门只收 {点火文本, capital_siphon_snapshot, game_theory_review, 人类修正,
边界状态, 上一轮 state_recovery}（DG-004 拒绝原始信息洪流）。
产出 main_agent_registration：A0 默认 decision=all_zero（数据质量不明时合法终态，
抗体 #9 / DG-011），human_adjudication_required=true（DG-009 永不绕过人类裁决）。
"""

from __future__ import annotations

from typing import Any

from .base import Agent


class MainAgent(Agent):
    event_type = "main_agent_registration"

    def build_payload(self, inbox: dict[str, Any]) -> dict[str, Any]:
        payload = {
            "decision": "all_zero",
            "basis_refs": inbox.get("basis_refs", []),
            "four_coordinates": {
                "time": "simulation window only",
                "cost": "unverified under no live data",
                "ranking": "undetermined",
                "supply_demand_tight_balance_regime": "undetermined",
            },
            "adversarial_review_summary": inbox.get(
                "adversarial_review_summary",
                "insufficient verified signal cost; all-zero remains legal",
            ),
            "human_adjudication_required": True,
            "state_recovery_required": True,
            "notes": "A0 template registration; not trading advice",
        }
        self.memory.remember(
            "all_zero_reason",
            {"reason": "data quality low / boundary META_MODE", "decision": "all_zero"},
            target_file="main_agent_state_memory.jsonl",
        )
        return payload
