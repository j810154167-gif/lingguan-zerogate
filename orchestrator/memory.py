"""记忆区体系：各 agent 独立私有记忆区 + 群组公共记忆区。

私有区（AgentMemory）：复用 agent_memory_contracts.json 中每个 agent 的
  remember_allowlist / denylist；append_only；按 memory_type 路由到该 agent 声明的
  memory_files 之一。运行产物落 runs/<run_id>/private/，文件名镜像契约中的 memory_files
  （独立记忆区结构与契约一致，但 run 级隔离，不污染既有 runtime 模板）。

公共区（GroupMemory）：群组共享事件总线 + 只读 registry 视图。由
  external_memory_substrate 托管，落 runs/<run_id>/shared/，append_only、可回放。

抗体 #4：私有区与公共区严格分离 —— agent 只能写自己的私有区 + 通过 substrate 写公共区，
不得直接读写他人私有区。
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .boundary import Boundary, BoundaryViolation

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_DIR = ROOT / "memory_system" / "registry"
RUNS_DIR = ROOT / "memory_system" / "runtime" / "runs"


def _load_memory_contracts() -> dict[str, Any]:
    path = REGISTRY_DIR / "agent_memory_contracts.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _append_jsonl(path: Path, record: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


class AgentMemory:
    """单个 agent 的独立私有记忆区（append_only，过 allow/deny 守卫）。"""

    def __init__(self, agent_name: str, run_dir: Path, contracts: dict[str, Any] | None = None):
        contracts = contracts or _load_memory_contracts()
        spec = contracts.get("agents", {}).get(agent_name)
        if spec is None:
            raise BoundaryViolation(f"agent_memory_contracts 中无此 agent：{agent_name}")
        self.agent_name = agent_name
        self.allow = set(spec.get("remember_allowlist", []))
        self.deny = set(spec.get("remember_denylist", []))
        # 镜像契约声明的 memory_files 文件名到 run 级私有目录。
        self.memory_files = [Path(p).name for p in spec.get("memory_files", [])]
        self.private_dir = run_dir / "private" / agent_name

    def remember(self, memory_type: str, record: dict[str, Any], target_file: str | None = None) -> Path:
        if memory_type not in self.allow:
            raise BoundaryViolation(
                f"{self.agent_name} 私有记忆：memory_type '{memory_type}' 不在 remember_allowlist"
            )
        if memory_type in self.deny:
            raise BoundaryViolation(
                f"{self.agent_name} 私有记忆：memory_type '{memory_type}' 命中 remember_denylist"
            )
        # 禁止存密钥 / 账户 / 真实订单数据（global_memory_rules）。
        for forbidden in ("secret", "account_data", "real_order_data", "token", "cookie"):
            if forbidden in json.dumps(record, ensure_ascii=False):
                raise BoundaryViolation(f"{self.agent_name} 私有记忆禁止写入 {forbidden}")
        target = target_file or (self.memory_files[0] if self.memory_files else f"{self.agent_name}.jsonl")
        if target_file and target_file not in self.memory_files:
            raise BoundaryViolation(f"{self.agent_name} 无此独立记忆文件：{target_file}")
        path = self.private_dir / target
        stored = {"memory_type": memory_type, **record}
        _append_jsonl(path, stored)
        return path

    def read(self, target_file: str | None = None) -> list[dict[str, Any]]:
        target = target_file or (self.memory_files[0] if self.memory_files else f"{self.agent_name}.jsonl")
        return _read_jsonl(self.private_dir / target)


class GroupMemory:
    """群组公共记忆区：共享事件总线 + 只读 registry 视图（append_only、可回放）。"""

    EVENT_BUS = "event_bus.jsonl"

    def __init__(self, run_id: str, boundary: Boundary | None = None):
        self.run_id = run_id
        self.run_dir = RUNS_DIR / run_id
        self.shared_dir = self.run_dir / "shared"
        self.boundary = boundary or Boundary()

    def append_event(self, record: dict[str, Any]) -> None:
        """公共区只接收已过守卫的 schema 合规事件（external_memory_substrate 调用）。"""
        self.boundary.assert_meta_mode(record)
        self.boundary.assert_dual_timestamp(record)
        _append_jsonl(self.shared_dir / self.EVENT_BUS, record)

    def replay(self) -> list[dict[str, Any]]:
        """回放公共事件总线（可审计、可复跑校验）。"""
        return _read_jsonl(self.shared_dir / self.EVENT_BUS)

    def write_registry_view(self, registries: list[str]) -> None:
        """落一份只读 registry 视图快照（群组共享只读上下文）。"""
        view = {"run_id": self.run_id, "registries_loaded": sorted(registries)}
        _append_jsonl(self.shared_dir / "registry_view.jsonl", view)
