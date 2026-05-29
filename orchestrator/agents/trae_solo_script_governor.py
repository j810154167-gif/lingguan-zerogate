"""trae_solo_script_governor：后台脚本流水 + 回放校验后勤。

A0 职责：对刚跑完的 run 做静态回放校验（复用 scripts/replay_simulation.py 的
validate_event 逻辑，不复制），产出 logistic_check_report。
禁止：盘中决策 / 候选推荐 / 注册 / trade_advice（DG-007）。它不产出固定事件流事件，
故不走 base.act()。
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

from ..boundary import BoundaryViolation
from .base import Agent

ROOT = Path(__file__).resolve().parents[2]
_REPLAY_PATH = ROOT / "scripts" / "replay_simulation.py"


def _load_replay_module():
    spec = importlib.util.spec_from_file_location("replay_simulation", _REPLAY_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


class TraeSoloScriptGovernor(Agent):
    event_type = None  # 校验/后勤角色，不产出事件流事件。

    def build_payload(self, inbox: dict[str, Any]) -> dict[str, Any]:  # pragma: no cover
        raise RuntimeError("script_governor 不产出事件流事件（仅静态校验）")

    def validate_run(self, events: list[dict[str, Any]]) -> dict[str, Any]:
        """复用 replay_simulation.validate_event 校验公共总线上的每个事件。"""
        replay = _load_replay_module()
        checked: list[str] = []
        issues: list[str] = []
        for event in events:
            etype = event.get("event_type")
            try:
                replay.validate_event(event, etype)
                # 额外校验：双时间戳齐全（A0 新增维度）。
                if not event.get("data_world_time") or not event.get("real_world_time"):
                    raise BoundaryViolation(f"{etype} 缺双时间戳")
                checked.append(etype)
            except Exception as exc:  # noqa: BLE001 - 记为后勤问题，不静默
                issues.append(f"{etype}: {exc}")
        report = {
            "report_type": "logistic_check_report",
            "events_checked": checked,
            "boundary_consistency_issue": issues,
            "replay_dry_run_result": "PASS" if not issues else "FAIL",
            "next_minimum_action": "human review replay report",
        }
        self.memory.remember(
            "replay_validation_result",
            {"result": report["replay_dry_run_result"], "events": checked},
            target_file="replay_validation_runs.jsonl",
        )
        return report
