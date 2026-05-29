"""编排器：按序驱动 6 个角色跑一轮 template 消息（A0 端到端骨架）。

流向（每跳经 IO 契约 + 漂移守卫，产物经 external_memory_substrate 落公共记忆区）：
  human_igniter 点火
    -> datatidescout 产快照
    -> game_theory_reviewer 产审查
    -> main_agent 产四元/注册（窄输入闸门）
    -> external_memory_substrate 产 state_recovery 并落盘
    -> trae_solo_script_governor 静态回放校验
    -> 回到 human_igniter（pending_adjudication 终态，永不绕过人类裁决）
"""

from __future__ import annotations

import uuid
from pathlib import Path
from typing import Any

from .boundary import Boundary
from .clock import Timeline
from .memory import RUNS_DIR, GroupMemory
from .model_router import ModelRouter
from .agents import (
    DataTideScout,
    ExternalMemorySubstrate,
    GameTheoryReviewer,
    HumanIgniter,
    MainAgent,
    TraeSoloScriptGovernor,
)

REGISTRIES_USED = [
    "agent_model_routing.json",
    "agent_io_contracts.json",
    "agent_memory_contracts.json",
    "drift_guard_rules.json",
]


class Conductor:
    def __init__(self, router: ModelRouter | None = None, run_id: str | None = None):
        self.run_id = run_id or f"A0-{uuid.uuid4().hex[:8]}"
        self.run_dir: Path = RUNS_DIR / self.run_id
        self.boundary = Boundary()
        self.timeline = Timeline()
        self.router = router or ModelRouter()
        self.group = GroupMemory(self.run_id, self.boundary)

        def make(cls, name):
            return cls(name, self.router, self.boundary, self.timeline, self.run_dir)

        self.human = make(HumanIgniter, "human_igniter")
        self.scout = make(DataTideScout, "datatidescout")
        self.reviewer = make(GameTheoryReviewer, "game_theory_reviewer")
        self.main = make(MainAgent, "main_agent")
        self.substrate = make(ExternalMemorySubstrate, "external_memory_substrate")
        self.substrate.bind_group_memory(self.group)
        self.governor = make(TraeSoloScriptGovernor, "trae_solo_script_governor")

    def run_round(self, ignition_text: str | None = None) -> dict[str, Any]:
        trace: list[dict[str, Any]] = []
        self.group.write_registry_view(REGISTRIES_USED)

        def step(msg):
            # 唯一公共写入通道：external_memory_substrate.commit。
            self.substrate.commit(msg)
            trace.append(
                {
                    "agent": msg.source,
                    "model_tier": self.router.model_tier(msg.source),
                    "model_adapter": msg.payload.get("_model_adapter", "n/a"),
                    "event_type": msg.event_type,
                    "guard": "PASS",
                }
            )
            return msg

        # 1) human_igniter 点火
        ignition = step(self.human.ignite("datatidescout", ignition_text))
        ig_ref = f"human_ignition:{ignition.real_world_time}"

        # 2) datatidescout 产快照
        snapshot = step(self.scout.act("game_theory_reviewer", {}, refs=[ig_ref]))
        snap_ref = f"data_tide_snapshot:{snapshot.real_world_time}"

        # 3) game_theory_reviewer 产审查
        review = step(
            self.reviewer.act(
                "main_agent", {"input_refs": [ig_ref, snap_ref]}, refs=[snap_ref]
            )
        )
        rev_ref = f"game_theory_review:{review.real_world_time}"

        # 4) main_agent 产四元/注册（窄输入闸门）
        registration = step(
            self.main.act(
                "external_memory_substrate",
                {"basis_refs": [snap_ref, rev_ref]},
                refs=[snap_ref, rev_ref],
            )
        )

        # 5) external_memory_substrate 产 state_recovery
        recovery = step(
            self.substrate.act(
                "human_igniter",
                {
                    "completed": [
                        "human_ignition",
                        "data_tide_snapshot",
                        "game_theory_review",
                        "main_agent_registration",
                    ]
                },
            )
        )

        # 6) trae_solo_script_governor 静态回放校验
        report = self.governor.validate_run(self.group.replay())
        trace.append(
            {
                "agent": "trae_solo_script_governor",
                "model_tier": self.router.model_tier("trae_solo_script_governor"),
                "event_type": "logistic_check_report",
                "guard": report["replay_dry_run_result"],
            }
        )

        # 7) 回到 human_igniter：pending_adjudication 终态
        pending = self.human.await_adjudication(
            {
                "run_id": self.run_id,
                "registration_decision": registration.payload.get("decision"),
                "replay_result": report["replay_dry_run_result"],
            }
        )
        trace.append(
            {
                "agent": "human_igniter",
                "model_tier": "none",
                "event_type": "pending_adjudication",
                "guard": "PASS",
            }
        )

        return {
            "run_id": self.run_id,
            "run_dir": str(self.run_dir),
            "trace": trace,
            "report": report,
            "pending_adjudication": pending,
            "freeze_anchor": recovery.payload.get("freeze_anchor"),
        }
