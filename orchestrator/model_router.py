"""模型路由：每个 agent 槽位模型无关、可替换、不写死。

从 agent_model_routing.json 解析每个 agent 的 model_tier / forbidden_uses 等，
通过 ModelAdapter 接口注入"智力"。A0 默认 StubModelAdapter（输出 template 占位，
零智力）。未来为不同槽位接入不同真实模型时，调用 register_adapter() 即可，
编排骨架无需改动。

边界：StubModelAdapter 无网络、无密钥读取（红线：不调外部 API / 不读密钥）。
"""

from __future__ import annotations

import json
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_DIR = ROOT / "memory_system" / "registry"


class ModelAdapter(ABC):
    """智力槽位接口。agent 定义输出"形状"，adapter 填充"值"。

    fill() 接收 agent 自己构造的 template payload（契约形状由代码/schema 决定），
    返回填充后的 payload。这样形式层（契约）属代码，智力（取值）属可替换模型。
    """

    name: str = "abstract"

    @abstractmethod
    def fill(self, agent_name: str, template_payload: dict[str, Any]) -> dict[str, Any]:
        ...


class StubModelAdapter(ModelAdapter):
    """A0 默认：原样返回 template 占位值，不注入任何真实智力。"""

    name = "stub"

    def fill(self, agent_name: str, template_payload: dict[str, Any]) -> dict[str, Any]:
        payload = dict(template_payload)
        payload.setdefault("_model_slot", agent_name)
        payload["_model_adapter"] = self.name
        return payload


class EchoAdapter(ModelAdapter):
    """用于验证"槽位模型可替换"：注入后行为可见地改变，证明未写死。"""

    name = "echo"

    def __init__(self, marker: str = "echo") -> None:
        self.marker = marker

    def fill(self, agent_name: str, template_payload: dict[str, Any]) -> dict[str, Any]:
        payload = dict(template_payload)
        payload["_model_slot"] = agent_name
        payload["_model_adapter"] = self.name
        payload["_echo_marker"] = self.marker
        return payload


class ModelRouter:
    """槽位 -> (model_tier, adapter) 解析；支持运行时替换 adapter。"""

    def __init__(self, default_adapter: ModelAdapter | None = None) -> None:
        self.routing = self._load()
        self.tiers: dict[str, str] = {
            name: spec.get("model_tier", "none")
            for name, spec in self.routing.get("agents", {}).items()
        }
        self._default = default_adapter or StubModelAdapter()
        self._adapters: dict[str, ModelAdapter] = {}

    @staticmethod
    def _load() -> dict[str, Any]:
        path = REGISTRY_DIR / "agent_model_routing.json"
        return json.loads(path.read_text(encoding="utf-8"))

    def model_tier(self, agent_name: str) -> str:
        if agent_name not in self.tiers:
            raise KeyError(f"agent_model_routing 中无此 agent：{agent_name}")
        return self.tiers[agent_name]

    def register_adapter(self, agent_name: str, adapter: ModelAdapter) -> None:
        """未来为某槽位插入不同智力模型的唯一入口。"""
        self.model_tier(agent_name)  # 校验槽位存在
        self._adapters[agent_name] = adapter

    def adapter(self, agent_name: str) -> ModelAdapter:
        return self._adapters.get(agent_name, self._default)

    def forbidden_uses(self, agent_name: str) -> list[str]:
        return self.routing.get("agents", {}).get(agent_name, {}).get("forbidden_uses", [])
