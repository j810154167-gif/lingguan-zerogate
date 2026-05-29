"""Agent 基类：绑定 model 槽位 + 私有记忆区 + 入/出守卫钩子。

每个 agent 是独立轻对象，只负责自己的一跳（红线：禁止把多职责塞进一个重型调用）。
子类只需实现 build_payload()（定义输出的契约形状），由注入的 ModelAdapter 填值。
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from ..boundary import Boundary
from ..clock import Timeline
from ..memory import AgentMemory
from ..message import Message
from ..model_router import ModelRouter


class Agent:
    #: 子类覆盖：该角色产出的事件类型；None 表示无固定事件（如纯校验角色）。
    event_type: str | None = None

    def __init__(
        self,
        name: str,
        router: ModelRouter,
        boundary: Boundary,
        timeline: Timeline,
        run_dir: Path,
    ) -> None:
        self.name = name
        self.router = router
        self.boundary = boundary
        self.timeline = timeline
        self.model_tier = router.model_tier(name)
        self.model = router.adapter(name)
        # 每个 agent 绑定自己的独立私有记忆区。
        self.memory = AgentMemory(name, run_dir)

    # --- 子类实现 -----------------------------------------------------------
    def build_payload(self, inbox: dict[str, Any]) -> dict[str, Any]:
        """构造符合事件 schema 的 template payload（契约形状由代码决定）。"""
        raise NotImplementedError

    # --- 通用一跳：接收 -> 取值 -> 守卫 -> 产出 -----------------------------
    def act(self, target: str, inbox: dict[str, Any], refs: list[str] | None = None) -> Message:
        if self.event_type is None:
            raise RuntimeError(f"{self.name} 无固定事件类型，不能用 act()")
        # 入站守卫（对收到的上游事件做契约校验）。
        for upstream in inbox.values():
            if isinstance(upstream, dict) and upstream.get("event_type"):
                self.boundary.guard_input(self.name, upstream)
        # 取值：adapter 填充（A0 为 stub，返回 template 占位）。
        template = self.build_payload(inbox)
        payload = self.model.fill(self.name, template)
        data_t, real_t = self.timeline.now()
        msg = Message(
            event_type=self.event_type,
            source=self.name,
            target=target,
            payload=payload,
            data_world_time=data_t,
            real_world_time=real_t,
            refs=refs or [],
        )
        # 出站守卫：越权 / trade advice / 缺时间戳 / 绕过人类 全部拦截。
        self.boundary.guard_output(self.name, msg.to_record())
        return msg
