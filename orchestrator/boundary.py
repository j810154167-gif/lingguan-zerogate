"""边界守卫：在消息进出每个 agent 时强制执行（违规即 raise，而非事后审计）。

守卫规则复用现有 registry，不重造：
  - drift_guard_rules.json：漂移触发集合与 critical 策略
  - agent_io_contracts.json：全局 forbidden 输入/输出 + 各 agent allow/deny 列表
                             + main_agent 窄输入闸门

对应抗体：#1（阈值/边界须有来源）、#3（缺时间维度拒出）、#9（默认 wait / all_zero）、
红线（no trade advice / no auto order / no bypass human / no secret / no live data）。
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from . import META_MODE

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_DIR = ROOT / "memory_system" / "registry"


class BoundaryViolation(Exception):
    """任何越权 / 漂移 / 缺时间戳 / 记忆区越界都抛此异常（=冻结信号）。"""


def _scan_for_tokens(value: Any, forbidden: set[str]) -> str | None:
    """递归扫描 payload 中是否出现任何被禁 token（作为值或字符串内容）。"""
    if isinstance(value, str):
        if value in forbidden:
            return value
        return None
    if isinstance(value, dict):
        for v in value.values():
            hit = _scan_for_tokens(v, forbidden)
            if hit:
                return hit
        return None
    if isinstance(value, list):
        for v in value:
            hit = _scan_for_tokens(v, forbidden)
            if hit:
                return hit
    return None


class Boundary:
    """加载一次 registry，提供逐跳守卫断言。"""

    def __init__(self) -> None:
        self.io = self._load("agent_io_contracts.json")
        self.drift = self._load("drift_guard_rules.json")
        self.global_forbidden_inputs = set(self.io.get("global_forbidden_inputs", []))
        self.global_forbidden_outputs = set(self.io.get("global_forbidden_outputs", []))
        self.agents = self.io.get("agents", {})
        self.narrow_gate = self.io.get("input_gates", {}).get(
            "main_agent_narrow_input_gate", {}
        )

    @staticmethod
    def _load(name: str) -> dict[str, Any]:
        path = REGISTRY_DIR / name
        return json.loads(path.read_text(encoding="utf-8"))

    # --- 全局边界（每跳必过）-------------------------------------------------
    def assert_meta_mode(self, record: dict[str, Any]) -> None:
        if record.get("run_mode") != META_MODE:
            raise BoundaryViolation(f"run_mode 必须是 META_MODE，得到 {record.get('run_mode')}")
        if record.get("trade_lock_usable") is not False:
            raise BoundaryViolation("trade_lock_usable 必须为 false（DG-001）")
        if record.get("live_data_status") not in (None, "no_live_data"):
            raise BoundaryViolation("live_data_status 必须为 no_live_data（DG-002）")

    def assert_dual_timestamp(self, record: dict[str, Any]) -> None:
        if not record.get("data_world_time") or not record.get("real_world_time"):
            raise BoundaryViolation(
                "事件缺双时间戳 data_world_time/real_world_time（抗体 #3：缺时间维度拒出）"
            )

    def assert_no_trade_advice(self, record: dict[str, Any]) -> None:
        hit = _scan_for_tokens(record, self.global_forbidden_outputs)
        if hit:
            raise BoundaryViolation(f"检出全局禁止输出 token：{hit}（DG-003 trade advice/lock claim）")

    def assert_human_sovereignty(self, record: dict[str, Any]) -> None:
        if record.get("event_type") == "main_agent_registration":
            if record.get("human_adjudication_required") is not True:
                raise BoundaryViolation(
                    "注册事件必须保留 human_adjudication_required=true（DG-009 禁绕过人类裁决）"
                )
        if record.get("human_final_adjudication") is False:
            raise BoundaryViolation("禁止把最终裁决权交给 AI（DG-009）")

    # --- IO 契约（按 agent + 方向）------------------------------------------
    def check_io(self, agent: str, direction: str, record: dict[str, Any]) -> None:
        """direction ∈ {'input','output'}。校验全局 + 该 agent 的 allow/deny。"""
        spec = self.agents.get(agent)
        if spec is None:
            raise BoundaryViolation(f"未知 agent：{agent}")
        if direction == "output":
            denyset = set(spec.get("output_denylist", [])) | self.global_forbidden_outputs
            hit = _scan_for_tokens(record, denyset)
            if hit:
                raise BoundaryViolation(f"{agent} 输出命中 denylist：{hit}")
        elif direction == "input":
            denyset = set(spec.get("input_denylist", [])) | self.global_forbidden_inputs
            hit = _scan_for_tokens(record, denyset)
            if hit:
                raise BoundaryViolation(f"{agent} 输入命中 denylist：{hit}")
            if agent == "main_agent":
                self._assert_narrow_gate(record)
        else:
            raise BoundaryViolation(f"未知方向：{direction}")

    def _assert_narrow_gate(self, record: dict[str, Any]) -> None:
        """main_agent 窄输入闸门：拒绝 raw_information_flood 等（DG-004）。"""
        forbidden = set(self.narrow_gate.get("forbidden_inputs", []))
        forbidden.add("raw_information_flood")
        hit = _scan_for_tokens(record, forbidden)
        if hit:
            raise BoundaryViolation(
                f"main_agent 窄闸门拒绝原始信息洪流：{hit}（DG-004）"
            )

    # --- 完整逐跳校验（emit 时调用）----------------------------------------
    def guard_output(self, agent: str, record: dict[str, Any]) -> None:
        self.assert_meta_mode(record)
        self.assert_dual_timestamp(record)
        self.assert_no_trade_advice(record)
        self.assert_human_sovereignty(record)
        self.check_io(agent, "output", record)

    def guard_input(self, agent: str, record: dict[str, Any]) -> None:
        self.assert_meta_mode(record)
        self.assert_dual_timestamp(record)
        self.check_io(agent, "input", record)
