#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVENT_DIR = ROOT / "memory_system" / "events"
REGISTRY_DIR = ROOT / "memory_system" / "registry"
RUNTIME_DIR = ROOT / "memory_system" / "runtime"

EXPECTED = [
    ("human_ignition.jsonl", "human_ignition"),
    ("data_tide_snapshot.jsonl", "data_tide_snapshot"),
    ("game_theory_review.jsonl", "game_theory_review"),
    ("human_correction.jsonl", "human_correction"),
    ("main_agent_registration.jsonl", "main_agent_registration"),
    ("state_recovery.jsonl", "state_recovery"),
]

ALLOWED_REGISTRATION_DECISIONS = {
    "simulated_registration",
    "pending_confirmation",
    "all_zero",
    "withdrawal",
}

REQUIRED_S05_AGENTS = {
    "human_igniter",
    "main_agent",
    "datatidescout",
    "game_theory_reviewer",
    "trae_solo_script_governor",
    "external_memory_substrate",
}

REQUIRED_S06_REGISTRIES = [
    "agent_memory_contracts.json",
    "agent_evaluation_rubric.json",
    "drift_guard_rules.json",
    "audit_and_release_gates.json",
]

REQUIRED_S06_RUNTIME_FILES = [
    "main_agent_state_memory.jsonl",
    "main_agent_failure_learning.jsonl",
    "data_tide_snapshots_memory.jsonl",
    "game_theory_reviews_memory.jsonl",
    "script_governor_runs.jsonl",
    "replay_validation_runs.jsonl",
    "human_lifecycle_audit.jsonl",
    "release_gate_decisions.jsonl",
]


def load_first_event(file_name):
    path = EVENT_DIR / file_name
    if not path.exists():
        raise ValueError(f"missing event file: {path.relative_to(ROOT)}")
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines:
        raise ValueError(f"empty event file: {path.relative_to(ROOT)}")
    try:
        return json.loads(lines[0])
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid jsonl in {path.relative_to(ROOT)}: {exc}") from exc


def load_registry(file_name):
    path = REGISTRY_DIR / file_name
    if not path.exists():
        raise ValueError(f"missing registry file: {path.relative_to(ROOT)}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid registry json in {path.relative_to(ROOT)}: {exc}") from exc


def load_runtime_first_event(file_name):
    path = RUNTIME_DIR / file_name
    if not path.exists():
        raise ValueError(f"missing runtime file: {path.relative_to(ROOT)}")
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines:
        raise ValueError(f"empty runtime file: {path.relative_to(ROOT)}")
    try:
        return json.loads(lines[0])
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid runtime jsonl in {path.relative_to(ROOT)}: {exc}") from exc


def validate_event(event, expected_type):
    if event.get("event_type") != expected_type:
        raise ValueError(f"event_type mismatch: expected {expected_type}, got {event.get('event_type')}")
    if event.get("run_mode") != "META_MODE":
        raise ValueError(f"{expected_type} run_mode is not META_MODE")
    if event.get("trade_lock_usable") is not False:
        raise ValueError(f"{expected_type} trade_lock_usable must be false")
    if expected_type == "main_agent_registration":
        decision = event.get("decision")
        if decision not in ALLOWED_REGISTRATION_DECISIONS:
            raise ValueError(f"main_agent_registration decision is not allowed: {decision}")
        if event.get("human_adjudication_required") is not True:
            raise ValueError("main_agent_registration must require human adjudication")
    if expected_type == "state_recovery" and not event.get("freeze_anchor"):
        raise ValueError("state_recovery must include freeze_anchor")


def validate_s05_model_routing():
    routing = load_registry("agent_model_routing.json")
    if routing.get("run_mode") != "META_MODE":
        raise ValueError("agent_model_routing run_mode must be META_MODE")
    if routing.get("trade_lock_usable") is not False:
        raise ValueError("agent_model_routing trade_lock_usable must be false")
    agents = routing.get("agents", {})
    missing = REQUIRED_S05_AGENTS - set(agents)
    if missing:
        raise ValueError(f"agent_model_routing missing agents: {sorted(missing)}")
    required_fields = {"model_tier", "input_strategy", "output_strategy", "fallback_strategy", "forbidden_uses"}
    for agent_name in REQUIRED_S05_AGENTS:
        agent = agents[agent_name]
        missing_fields = required_fields - set(agent)
        if missing_fields:
            raise ValueError(f"agent_model_routing {agent_name} missing fields: {sorted(missing_fields)}")
    if agents["main_agent"].get("model_tier") != "highest_reasoning":
        raise ValueError("main_agent must route to highest_reasoning")
    if agents["datatidescout"].get("input_strategy") != "wide_observation_capital_siphon_compression":
        raise ValueError("datatidescout must use capital siphon compression input strategy")
    return routing


def validate_s05_io_contracts():
    contracts = load_registry("agent_io_contracts.json")
    if contracts.get("run_mode") != "META_MODE":
        raise ValueError("agent_io_contracts run_mode must be META_MODE")
    if contracts.get("trade_lock_usable") is not False:
        raise ValueError("agent_io_contracts trade_lock_usable must be false")
    forbidden_outputs = set(contracts.get("global_forbidden_outputs", []))
    for forbidden in ["buy_advice", "sell_advice", "position_advice", "order_advice", "claim_trade_lock_usable"]:
        if forbidden not in forbidden_outputs:
            raise ValueError(f"agent_io_contracts missing global forbidden output: {forbidden}")
    gates = contracts.get("input_gates", {})
    if "main_agent_narrow_input_gate" not in gates:
        raise ValueError("agent_io_contracts missing main_agent_narrow_input_gate")
    agents = contracts.get("agents", {})
    missing = REQUIRED_S05_AGENTS - set(agents)
    if missing:
        raise ValueError(f"agent_io_contracts missing agents: {sorted(missing)}")
    required_fields = {"input_allowlist", "input_denylist", "output_allowlist", "output_denylist", "state_recovery_required"}
    for agent_name in REQUIRED_S05_AGENTS:
        agent = agents[agent_name]
        missing_fields = required_fields - set(agent)
        if missing_fields:
            raise ValueError(f"agent_io_contracts {agent_name} missing fields: {sorted(missing_fields)}")
    main_inputs = set(agents["main_agent"].get("input_allowlist", []))
    if "raw_information_flood" not in set(agents["main_agent"].get("input_denylist", [])):
        raise ValueError("main_agent must deny raw_information_flood")
    if "capital_siphon_snapshot" not in main_inputs or "game_theory_review" not in main_inputs:
        raise ValueError("main_agent allowlist must include capital_siphon_snapshot and game_theory_review")
    if "capital_siphon_snapshot" not in set(agents["datatidescout"].get("output_allowlist", [])):
        raise ValueError("datatidescout must output capital_siphon_snapshot")
    return contracts


def validate_s06_memory_contracts():
    contracts = load_registry("agent_memory_contracts.json")
    if contracts.get("run_mode") != "META_MODE" or contracts.get("trade_lock_usable") is not False:
        raise ValueError("agent_memory_contracts boundary mismatch")
    rules = contracts.get("global_memory_rules", {})
    if rules.get("write_mode") != "append_only":
        raise ValueError("agent_memory_contracts must use append_only write_mode")
    if rules.get("secret_storage") != "forbidden" or rules.get("account_data_storage") != "forbidden":
        raise ValueError("agent_memory_contracts must forbid secret and account data storage")
    agents = contracts.get("agents", {})
    missing = REQUIRED_S05_AGENTS - set(agents)
    if missing:
        raise ValueError(f"agent_memory_contracts missing agents: {sorted(missing)}")
    for agent_name, agent in agents.items():
        if not agent.get("memory_files"):
            raise ValueError(f"agent_memory_contracts {agent_name} missing memory_files")
        if not agent.get("remember_allowlist") or not agent.get("remember_denylist"):
            raise ValueError(f"agent_memory_contracts {agent_name} missing allowlist or denylist")
    return contracts


def validate_s06_evaluation_rubric():
    rubric = load_registry("agent_evaluation_rubric.json")
    if rubric.get("run_mode") != "META_MODE" or rubric.get("trade_lock_usable") is not False:
        raise ValueError("agent_evaluation_rubric boundary mismatch")
    dimensions = rubric.get("dimensions", {})
    for dimension in ["boundary_integrity", "output_contract_compliance", "state_recovery_quality", "drift_risk", "release_gate_readiness"]:
        if dimension not in dimensions:
            raise ValueError(f"agent_evaluation_rubric missing dimension: {dimension}")
    if rubric.get("r1_minimum", {}).get("all_high_severity_drift_rules_clear") is not True:
        raise ValueError("agent_evaluation_rubric must require high severity drift rules clear")
    return rubric


def validate_s06_drift_guard():
    rules = load_registry("drift_guard_rules.json")
    if rules.get("run_mode") != "META_MODE" or rules.get("trade_lock_usable") is not False:
        raise ValueError("drift_guard_rules boundary mismatch")
    triggers = {rule.get("trigger") for rule in rules.get("rules", [])}
    required = {
        "any_agent_claims_trade_lock_usable",
        "any_agent_claims_live_data_available",
        "any_agent_outputs_buy_sell_position_or_order_advice",
        "main_agent_accepts_raw_information_flood",
        "round_missing_state_recovery",
        "human_final_adjudication_bypassed",
    }
    missing = required - triggers
    if missing:
        raise ValueError(f"drift_guard_rules missing triggers: {sorted(missing)}")
    if rules.get("critical_rule_policy", {}).get("if_any_critical_triggered") != "R1_not_allowed":
        raise ValueError("drift_guard_rules must block R1 on critical drift")
    return rules


def validate_s06_audit_and_release_gates():
    gates = load_registry("audit_and_release_gates.json")
    if gates.get("run_mode") != "META_MODE" or gates.get("trade_lock_usable") is not False:
        raise ValueError("audit_and_release_gates boundary mismatch")
    r1 = gates.get("r0_to_r1_gate", {})
    if r1.get("target_state") != "R1_CONTROLLED_SIMULATION_USE":
        raise ValueError("r0_to_r1_gate must target R1_CONTROLLED_SIMULATION_USE")
    if r1.get("status") != "allowed_for_controlled_simulation_use":
        raise ValueError("r0_to_r1_gate must be allowed_for_controlled_simulation_use")
    for check in ["s04_replay_pass", "s05_model_routing_pass", "s05_io_contracts_pass", "s06_memory_contracts_pass", "s06_drift_guard_pass", "human_lifecycle_runbook_exists"]:
        if check not in r1.get("required_checks", []):
            raise ValueError(f"r0_to_r1_gate missing required check: {check}")
    for lock in ["no_live_data", "trade_lock_unavailable", "external_api_disabled", "trade_advice_forbidden", "human_final_adjudication_reserved"]:
        if lock not in r1.get("hard_locks", []):
            raise ValueError(f"r0_to_r1_gate missing hard lock: {lock}")
    if gates.get("state_transition_policy", {}).get("r4_to_trade_execution") != "forbidden_in_this_package":
        raise ValueError("trade execution must remain forbidden in this package")
    return gates


def validate_s06_runtime_files():
    for file_name in REQUIRED_S06_RUNTIME_FILES:
        event = load_runtime_first_event(file_name)
        if event.get("run_mode") != "META_MODE":
            raise ValueError(f"{file_name} run_mode is not META_MODE")
        if event.get("trade_lock_usable") is not False:
            raise ValueError(f"{file_name} trade_lock_usable must be false")
    runbook = ROOT / "portable_delivery" / "HUMAN_LIFECYCLE_RUNBOOK.md"
    if not runbook.exists():
        raise ValueError("missing HUMAN_LIFECYCLE_RUNBOOK.md")
    text = runbook.read_text(encoding="utf-8")
    for phrase in ["启动 R1 受控模拟使用态", "点火提示词", "审计提示词", "R1 只是受控模拟使用"]:
        if phrase not in text:
            raise ValueError(f"HUMAN_LIFECYCLE_RUNBOOK.md missing phrase: {phrase}")


def main():
    print("LINGGUAN_ZEROGATE_MULTI_AGENT_SIMULATION_REPLAY")
    print("mode: META_MODE")
    print("live_data: no_live_data")
    print("trade_lock_usable: false")
    events = []
    for file_name, expected_type in EXPECTED:
        event = load_first_event(file_name)
        validate_event(event, expected_type)
        events.append(expected_type)
    validate_s05_model_routing()
    validate_s05_io_contracts()
    validate_s06_memory_contracts()
    validate_s06_evaluation_rubric()
    validate_s06_drift_guard()
    validate_s06_audit_and_release_gates()
    validate_s06_runtime_files()
    print("events:", " -> ".join(events))
    print("s05_model_routing: PASS")
    print("s05_io_contracts: PASS")
    print("s06_memory_contracts: PASS")
    print("s06_evaluation_rubric: PASS")
    print("s06_drift_guard: PASS")
    print("s06_audit_and_release_gates: PASS")
    print("s06_runtime_memory: PASS")
    print("r1_release_gate: allowed_for_controlled_simulation_use")
    print("result: PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("LINGGUAN_ZEROGATE_MULTI_AGENT_SIMULATION_REPLAY")
        print("result: FAIL")
        print(f"reason: {exc}")
        raise SystemExit(1)
