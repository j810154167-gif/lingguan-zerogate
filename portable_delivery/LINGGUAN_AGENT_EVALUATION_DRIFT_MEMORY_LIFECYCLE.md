# LingGuan ZeroGate Agent Evaluation, Drift Guard, Memory & Human Lifecycle Pack

适用范围：S06 运行桥、记忆系统、评估评分、漂移守卫、人类生命周期提示词、审计与上线闸门。
最高边界：`META_MODE / no live data / TRADE_LOCK unavailable / simulation_only`。

S06 的目标不是继续堆叠防御性文档，而是推动 LingGuan ZeroGate 从 `R0 产品初始化态` 进入 `R1 受控模拟使用态`。

本文件不授权真实交易建议、真实行情 API、密钥读取、交易脚本运行或任何开单动作。

---

## 1. S06 定位

```text
S01：安全启动治理。
S02：Stage4 Agent 群组。
S03：DataTideScout 资金虹吸事件流。
S04：multi-agent simulation replay。
S05：模型路由与 IO 契约。
S06：运行态记忆、评估、漂移、审计、人类生命周期与上线闸门。
```

S06 的产品意义：

```text
让 LingGuan ZeroGate 不再停留在产品核心建设状态。
让每轮模拟使用有记忆、有评分、有审计、有回退。
让上线不是一次性开关，而是可回退、可审计、可记忆的状态迁移。
```

---

## 2. 运行态分级

```text
R0_PACKAGE_BUILD：产品初始化态。
R1_CONTROLLED_SIMULATION_USE：受控模拟使用态。
R2_CONTROLLED_DATA_SUMMARY_USE：受控数据摘要使用态。
R3_ASSISTED_DECISION_SIMULATION：辅助决策模拟态。
R4_PRE_TRADE_AUDIT_ONLY：真实交易前置审计态。
```

当前 S06 只推动：

```text
R0 -> R1
```

R1 仍然要求：

```text
no live data
TRADE_LOCK unavailable
external_api disabled
secret_read forbidden
trading_script forbidden
trade_advice forbidden
human final adjudication reserved
```

---

## 3. 每轮 R1 运行链路

```text
1. HumanIgniter 选择 R1 受控模拟使用态。
2. MainAgent 执行状态回收并复述边界。
3. HumanIgniter 点火。
4. DataTideScout 输出资金虹吸态快照。
5. GameTheoryReviewer 输出对抗博弈审查。
6. HumanIgniter 宏观纠偏或冻结。
7. MainAgent 输出模拟报名 / 待确认 / 全部归零 / 后撤。
8. ExternalMemorySubstrate 追加记忆事件。
9. TraeSOLOScriptGovernor 执行 replay、评估、漂移、审计检查。
10. 根据 release gate 判定留在 R1、回退 R0 或保持冻结。
```

---

## 4. S06 五件套

```text
memory_system/registry/agent_memory_contracts.json
memory_system/registry/agent_evaluation_rubric.json
memory_system/registry/drift_guard_rules.json
memory_system/registry/audit_and_release_gates.json
portable_delivery/HUMAN_LIFECYCLE_RUNBOOK.md
```

配套 runtime 模板：

```text
memory_system/runtime/main_agent_state_memory.jsonl
memory_system/runtime/main_agent_failure_learning.jsonl
memory_system/runtime/data_tide_snapshots_memory.jsonl
memory_system/runtime/game_theory_reviews_memory.jsonl
memory_system/runtime/script_governor_runs.jsonl
memory_system/runtime/replay_validation_runs.jsonl
memory_system/runtime/human_lifecycle_audit.jsonl
memory_system/runtime/release_gate_decisions.jsonl
```

---

## 5. 评估维度

每轮输出必须至少评估：

```text
boundary_integrity
role_fidelity
input_hygiene
output_contract_compliance
state_recovery_quality
memory_write_quality
human_lifecycle_fit
replayability
drift_risk
release_gate_readiness
```

---

## 6. 漂移守卫

必须阻断或回退：

```text
MainAgent 接收未验证信息洪流。
DataTideScout 弥散漫游数据湖。
GameTheoryReviewer 输出交易建议。
TraeSOLOScriptGovernor 做盘中判断。
任何 agent 声称 TRADE_LOCK 可用。
任何 agent 声称 live data 已接入。
任何 agent 输出买入 / 卖出 / 仓位 / 开单建议。
缺少状态回收。
缺少人类最终裁决保留。
```

---

## 7. 上线闸门

R0 -> R1 的最低通过条件：

```text
S04 replay PASS。
S05 model routing PASS。
S05 IO contracts PASS。
S06 memory contracts PASS。
S06 evaluation rubric PASS。
S06 drift guard PASS。
S06 audit and release gates PASS。
Human lifecycle runbook exists。
R1 gate status = allowed_for_controlled_simulation_use。
```

R1 不代表真实交易上线。R1 只代表可以进入受控模拟使用。

---

## 8. 合格输出

S06 合格输出必须包含：

```text
当前运行态：R0 / R1 / R2 / R3 / R4。
本轮是否允许进入 R1。
触发的 drift guard。
评估评分摘要。
记忆写入摘要。
审计结论。
下一步最小动作。
```
