"""game_theory_reviewer：探针 / 信号成本 / 蜜罐 / 背叛 风险审查。

消费 capital_siphon_snapshot（+ 点火摘要），产出 game_theory_review。
A0：风险未知，conclusion 默认 recommend_all_zero（风险不明 + 低信号成本时降权）。
禁止：candidate_recommendation / trade_advice（DG-006）。
"""

from __future__ import annotations

from typing import Any

from .base import Agent


class GameTheoryReviewer(Agent):
    event_type = "game_theory_review"

    def build_payload(self, inbox: dict[str, Any]) -> dict[str, Any]:
        payload = {
            "input_refs": inbox.get("input_refs", []),
            "probe_risk": "unknown",
            "signal_cost_level": "unknown",
            "honeypot_risk": "unknown",
            "betrayal_risk": "unknown",
            "low_cost_info_downgraded": "unknown",
            "perfect_opportunity_downgraded": "unknown",
            "repeated_path_exposure": "unknown",
            "conclusion": "recommend_all_zero",
            "reason": "A0 template review; insufficient verified data under no live data",
        }
        self.memory.remember(
            "signal_cost_pattern",
            {"conclusion": payload["conclusion"], "basis": "no_live_data"},
            target_file="adversarial_pattern_library.jsonl",
        )
        return payload
