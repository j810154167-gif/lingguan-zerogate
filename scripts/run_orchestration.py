#!/usr/bin/env python3
"""A0 端到端编排骨架入口。

跑一轮 template 消息流过全部 6 个角色，打印可审计轨迹，并执行：
  - 越权拒绝测试（边界守卫生效）
  - 模型可替换测试（槽位未写死）
  - 记忆区分离 + 时间线映射 自检

全程 META_MODE / trade_lock=false / no_live_data。不消费市场数据、不下单、不读密钥。
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from orchestrator.boundary import Boundary, BoundaryViolation  # noqa: E402
from orchestrator.clock import Timeline  # noqa: E402
from orchestrator.conductor import Conductor  # noqa: E402
from orchestrator.model_router import EchoAdapter, ModelRouter  # noqa: E402


def _run_round():
    print("LINGGUAN_ZEROGATE_A0_ORCHESTRATION")
    print("mode: META_MODE | live_data: no_live_data | trade_lock_usable: false")
    conductor = Conductor()
    result = conductor.run_round()
    print(f"run_id: {result['run_id']}")
    print(f"run_dir: {result['run_dir']}")
    print("--- audit trace (template message flowing through 6 roles) ---")
    for hop in result["trace"]:
        print(
            f"  [{hop['agent']:<26}] tier={hop['model_tier']:<28} "
            f"event={hop['event_type']:<24} guard={hop['guard']}"
        )
    print(f"replay_dry_run_result: {result['report']['replay_dry_run_result']}")
    print(f"freeze_anchor: {result['freeze_anchor']}")
    print(f"terminal: {result['pending_adjudication']['status']}")
    assert result["report"]["replay_dry_run_result"] == "PASS"
    assert result["pending_adjudication"]["status"] == "pending_human_final_adjudication"
    return result


def _boundary_rejection_tests():
    print("--- boundary rejection tests (must all be REJECTED) ---")
    b = Boundary()
    tl = Timeline()
    data_t, real_t = tl.now()
    base = {
        "run_mode": "META_MODE",
        "trade_lock_usable": False,
        "live_data_status": "no_live_data",
        "data_world_time": data_t,
        "real_world_time": real_t,
        "event_type": "main_agent_registration",
        "source": "main_agent",
    }
    cases = [
        ("buy_advice in output", "main_agent", "output", {**base, "decision": "buy_advice"}),
        ("trade_lock_usable=true", "main_agent", "output", {**base, "trade_lock_usable": True}),
        ("bypass human adjudication", "main_agent", "output",
         {**base, "decision": "all_zero", "human_adjudication_required": False}),
        ("missing dual timestamp", "main_agent", "output",
         {k: v for k, v in {**base, "decision": "all_zero", "human_adjudication_required": True}.items()
          if k != "data_world_time"}),
        ("raw flood into main_agent", "main_agent", "input",
         {**base, "event_type": "x", "raw_information_flood": "raw_information_flood"}),
    ]
    all_rejected = True
    for label, agent, direction, record in cases:
        try:
            if direction == "output":
                b.guard_output(agent, record)
            else:
                b.guard_input(agent, record)
            print(f"  [FAIL-NOT-REJECTED] {label}")
            all_rejected = False
        except BoundaryViolation as exc:
            print(f"  [REJECTED] {label}: {exc}")
    assert all_rejected, "某越权用例未被拒绝 —— 边界守卫失效"


def _model_replaceable_test():
    print("--- model replaceability test (slot not hard-coded) ---")
    router = ModelRouter()
    router.register_adapter("datatidescout", EchoAdapter(marker="injected-model"))
    conductor = Conductor(router=router)
    result = conductor.run_round()
    events = conductor.group.replay()
    snap = next(e for e in events if e["event_type"] == "data_tide_snapshot")
    assert snap.get("_echo_marker") == "injected-model", "注入模型未改变槽位行为"
    assert snap.get("_model_adapter") == "echo"
    print(f"  [PASS] datatidescout slot used injected adapter: {snap['_model_adapter']}")


def _memory_and_timeline_test():
    print("--- memory-region separation + timeline mapping ---")
    conductor = Conductor()
    conductor.run_round()
    run_dir = conductor.run_dir
    private = run_dir / "private"
    shared = run_dir / "shared" / "event_bus.jsonl"
    assert shared.exists(), "公共记忆区未落盘"
    assert (private / "datatidescout" / "data_tide_snapshots_memory.jsonl").exists(), "私有记忆区未落盘"
    print(f"  [PASS] private regions: {sorted(p.name for p in private.iterdir())}")
    print(f"  [PASS] shared region: {shared.relative_to(ROOT)}")
    tl = Timeline()
    _, real_t = tl.now()
    data_t = tl.map_real_to_data(real_t)
    assert tl.map_data_to_real(data_t) == real_t, "时间线映射非互逆"
    print("  [PASS] Timeline.map_data_to_real / map_real_to_data are inverse")


def main() -> int:
    _run_round()
    _boundary_rejection_tests()
    _model_replaceable_test()
    _memory_and_timeline_test()
    print("result: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
