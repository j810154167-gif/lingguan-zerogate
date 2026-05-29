"""datatidescout：全局资本潮汐虹吸观察 -> 压缩为 capital_siphon_snapshot。

A0：no_live_data，故所有观察字段为 undetermined/unknown 占位，data_quality 低，
main_agent_submission 默认 recommend_all_zero（抗体 #9 / DG-011）。
禁止：registration / trade_advice / candidate_recommendation（output_denylist）。
"""

from __future__ import annotations

from typing import Any

from .base import Agent


class DataTideScout(Agent):
    event_type = "data_tide_snapshot"

    def build_payload(self, inbox: dict[str, Any]) -> dict[str, Any]:
        payload = {
            "coverage_window": "mock T-1 close to T morning simulation window",
            "primary_suction_source": "undetermined",
            "siphon_direction": "undetermined",
            "transmission_chain": {
                "upstream": "mock upstream unavailable under no live data",
                "relay": "mock relay unavailable under no live data",
                "downstream": "mock downstream unavailable under no live data",
                "a_share_candidate_channel": "undetermined in simulation",
            },
            "a_share_relevance": {
                "theme_absorption": "unknown",
                "auction_absorption": "unknown",
                "ranking_reorder": "unknown",
                "honeypot_risk": "unknown",
            },
            "data_quality": {
                "accuracy": "unknown",
                "timeliness": "unknown",
                "completeness": "low",
                "consistency": "unknown",
                "verifiability": "low",
            },
            "main_agent_submission": "recommend_all_zero",
            "notes": "template snapshot for A0 orchestration only; not live market data",
        }
        # 记入独立私有记忆区（资本潮汐快照历史）。
        self.memory.remember(
            "capital_siphon_snapshot",
            {"coverage_window": payload["coverage_window"], "verifiability": "low"},
            target_file="data_tide_snapshots_memory.jsonl",
        )
        return payload
