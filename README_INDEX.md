# 主运行 Agent 归零改造索引

## 0. 当前定位

本目录是王灵官主运行 agent 归零改造的规划与记忆底座工作区。

目标不是继续堆 prompt，而是将宿主 agent 从“参数优化型交易助手 / 脚本维修型 agent”重组为：

```text
人类主权下的审议、验证、报名型交易协同系统。
```

当前封装状态：

```text
运行模式：META_MODE
真实交易数据：无 live data
TRADE_LOCK 可用性：false
远端 GitHub 功能：已取消 / disabled
```

核心结构：

```text
人类点火 / 宏观纠偏 / 开单
↓
王灵官主意识：守界、归零、综合、报名
↓
前台数据要素专家：准确性、时效性、完整性、口径一致性、可复验性
↓
后台脚本编排治理层：采集、清洗、校验、调度、日志、回放
↓
外部共享记忆底座：事件化、可审计、可查询、可版本化
```

---

## 1. 顶层规格文件

### 1.1 归零程序总纲

```text
ZERO_PROGRAM_MASTER_PLAN.md
```

用途：定义归零目标、新王灵官定位、运行链、记忆系统、人脑提示词三位一体架构、全部归零纪律、AI 后撤纪律与分阶段落地路线。

### 1.2 运行链规格

```text
RUN_CHAIN_SPEC.md
```

用途：定义人类、王灵官、数据要素专家、后台脚本治理层的职责边界，以及 PREP_MODE、TRADE_LOCK、DECISION_WINDOW、REVIEW_MODE、META_MODE。

### 1.3 前台数据要素专家规格

```text
DATA_ELEMENT_AGENT_SPEC.md
```

用途：固定数据要素五项判断：准确性、时效性、完整性、口径一致性、可复验性。数据要素专家只判断“数据能不能信”，不给交易建议。

### 1.4 记忆系统规格

```text
MEMORY_SYSTEM_SPEC.md
```

用途：定义外部共享记忆底座、registry / events / state / protocols、事件不可变、修正靠追加、工作记忆隔离、密钥纪律与复盘升级链。

### 1.5 人脑提示词体系

```text
HUMAN_PROMPT_SYSTEM.md
HUMAN_INTERACTION_LIFECYCLE_PROMPTS.md
```

用途：

- `HUMAN_PROMPT_SYSTEM.md`：定义人脑侧精准触发器，包括点火、宏观纠偏、数据要素核验、全部归零、接收报名、开单前检查、盘后复盘、AI 后撤八张核心提示词卡片。
- `HUMAN_INTERACTION_LIFECYCLE_PROMPTS.md`：定义本 Git 仓库全项目生命周期的人类交互提示词，包括恢复、Git 锚点、运行链、数据要素、脚本治理、记忆系统、宿主改造、安全、交付、阶段切换、跨层调度、生产经验回流与分支执行校准。

### 1.6 Agent 能力分包规格

```text
AGENT_CAPABILITY_PACKAGES.md
```

用途：将能力边界从 skill 清单提升为能力包治理。

当前能力包：

```text
WangLingGuan-Core      可用：主意识包
Data-Element           可用：前台数据要素包
Script-Governance      可用：后台脚本治理包
Intel-Search           可用：情报搜索包
Repo-Ops               已取消：远端 GitHub / 交付包 disabled
```

### 1.7 主干-分支档案编码体系

```text
TRUNK_BRANCH_ARCHIVE_CODING_SYSTEM.md
```

用途：为主干派单、分支窗口、产物、状态回收、Git 锚点、memory_system 事件和远端宪法回流提供统一编码。当前首批编码包括：

```text
ZP-20260526-HC-PROMPT-001-cross-layer-orchestration
ZP-20260526-RF-CONSTITUTION-001-stage4-feedback
ZP-20260526-TR-DISPATCH-001-script-registry
ZP-20260526-BR-SCRIPT-001-S01-script-registry
```

原则：没有编码，就不进入主干回收；没有回收，就不进入经验回流；没有人类裁决，就不进入下一阶段。

---



```text
DELIVERY_PACKAGE.md
EVENT_SCHEMA.md
LEGACY_MEMORY_MIGRATION_PLAN.md
HOST_AGENT_PATCH_PLAN.md
```

说明：

- `DELIVERY_PACKAGE.md`：面向交付的封装说明，列出当前可用状态、禁止事项和后续启动顺序。
- `EVENT_SCHEMA.md`：定义 `memory_system/events/*.jsonl` 的事件 schema。
- `LEGACY_MEMORY_MIGRATION_PLAN.md`：规划旧 `memory/` 工作层如何映射到新事件底座；当前只规划，不迁移。
- `HOST_AGENT_PATCH_PLAN.md`：宿主补丁计划和已执行轻量补丁依据。

---

## 3. memory_system/registry

```text
memory_system/registry/data_sources.json
memory_system/registry/field_schema.json
memory_system/registry/script_registry.json
memory_system/registry/agent_roles.json
memory_system/registry/run_modes.json
```

说明：

- `data_sources.json`：v0.3.0；数据源事实表；只存环境变量名，不存明文密钥；远端 GitHub source 已标记 `cancelled_by_user`。
- `field_schema.json`：v0.2.0；关键字段口径，定义哪些字段可进入 TRADE_LOCK、是否需要冻结、缺失策略和可复验要求。
- `script_registry.json`：当前为空；尚未登记真实后台脚本生命周期。
- `agent_roles.json`：v0.3.0；王灵官、数据要素、脚本治理、Intel-Search 与 disabled Repo-Ops 的角色边界。
- `run_modes.json`：v0.2.0；所有运行模式均禁止 Repo-Ops；TRADE_LOCK 和 DECISION_WINDOW 为严格防污染模式。

---

## 4. memory_system/events

```text
memory_system/events/human_ignition.jsonl
memory_system/events/human_correction.jsonl
memory_system/events/agent_dispatch.jsonl
memory_system/events/agent_submission.jsonl
memory_system/events/data_quality.jsonl
memory_system/events/script_runs.jsonl
memory_system/events/trade_decision.jsonl
memory_system/events/review_notes.jsonl
memory_system/events/memory_decisions.jsonl
```

说明：

- 当前均为空事件流。
- 后续所有关键动作以 jsonl 追加方式写入。
- 事件不可变，修正靠追加 correction event。
- 事件格式见 `EVENT_SCHEMA.md`。

---

## 5. memory_system/state

```text
memory_system/state/current_run_mode.json
memory_system/state/latest_data_status.json
memory_system/state/current_watchlist_state.json
memory_system/state/active_strategy_context.json
```

当前状态：

- `current_run_mode.json`：v0.2.0；当前为 META_MODE；不是交易状态。
- `latest_data_status.json`：v0.2.0；`status=no_live_data`；`usable_for_trade_lock=false`。
- `current_watchlist_state.json`：v0.2.0；无候选池、无冻结 watchlist；`usable_for_trade_lock=false`。
- `active_strategy_context.json`：v0.2.0；未设置 live 策略版本和 regime；`usable_for_trade_lock=false`。

---

## 6. memory_system/protocols

```text
memory_system/protocols/dispatch_protocol.md
memory_system/protocols/submission_protocol.md
memory_system/protocols/memory_write_policy.md
memory_system/protocols/query_policy.md
```

说明：

- `dispatch_protocol.md`：王灵官向 Data-Element / Script-Governance / Intel-Search 派单；Repo-Ops 已取消且不得派单。
- `submission_protocol.md`：数据要素、脚本治理、情报与王灵官总报名格式；Repo-Ops 已取消且不提交报名。
- `memory_write_policy.md`：定义什么可写、什么禁止写、谁能写、何时不能写、如何升级；固定密钥零写入、工作记忆隔离、人类直觉保护。
- `query_policy.md`：定义不同运行模式和能力包下允许查询哪些记忆；固定 TRADE_LOCK 防污染与密钥零查询。

---

## 7. 宿主补丁状态

宿主路径：

```text
/Users/fiona/主运行agent改造/改造主体
```

已执行：

```text
SOUL.md     写入归零后最高纪律
AGENTS.md   写入 Zero Program Runtime Chain 入口
MEMORY.md   写入归零程序长期记忆摘要
TOOLS.md    去明文密钥化，并取消远端 GitHub 功能入口
```

注意：历史 TOOLS.md 曾出现真实 key / PAT，应视为已暴露风险；当前系统不再读取或使用远端 GitHub PAT。

---

## 8. 已完成清单

```text
1. ZERO_PROGRAM_MASTER_PLAN.md
2. RUN_CHAIN_SPEC.md
3. DATA_ELEMENT_AGENT_SPEC.md
4. MEMORY_SYSTEM_SPEC.md
5. HUMAN_PROMPT_SYSTEM.md
6. HUMAN_INTERACTION_LIFECYCLE_PROMPTS.md
7. TRUNK_BRANCH_ARCHIVE_CODING_SYSTEM.md
8. AGENT_CAPABILITY_PACKAGES.md
9. memory_system/ 最小初始化
10. README_INDEX.md
11. HOST_AGENT_PATCH_PLAN.md
12. 宿主第一批轻量补丁：SOUL.md / AGENTS.md / MEMORY.md
13. 宿主 TOOLS.md 去密钥化
14. 取消远端 GitHub / Repo-Ops 功能
15. memory_system/registry/data_sources.json v0.3.0
16. memory_system/registry/agent_roles.json v0.3.0
17. memory_system/registry/run_modes.json v0.2.0
18. memory_system/registry/field_schema.json v0.2.0
19. memory_system/state/current_run_mode.json v0.2.0
20. memory_system/state/latest_data_status.json v0.2.0
21. memory_system/state/current_watchlist_state.json v0.2.0
22. memory_system/state/active_strategy_context.json v0.2.0
23. memory_system/protocols/query_policy.md 升级
24. memory_system/protocols/memory_write_policy.md 升级
25. memory_system/protocols/dispatch_protocol.md 升级并禁用 Repo-Ops 派单
26. memory_system/protocols/submission_protocol.md 升级并禁用 Repo-Ops 报名
27. EVENT_SCHEMA.md
28. LEGACY_MEMORY_MIGRATION_PLAN.md
29. DELIVERY_PACKAGE.md
30. HUMAN_INTERACTION_LIFECYCLE_PROMPTS.md 跨层调度与分支执行校准章节
31. HUMAN_INTERACTION_LIFECYCLE_PROMPTS.md 档案编码与刻意练习章节
32. 远端宪法仓库 Stage 4 草案已在 `_remote_work/human-ai-symbiosis-constitution/` 维护式落位
```

---

## 8. LingGuan ZeroGate core replay simulation replay 路线

```text
S01：安全启动治理治理层
S02：Stage4 Agent 群组实战治理层
S03：DataTideScout 资金虹吸态事件流层
S04：LingGuan ZeroGate 多 agent simulation replay 层
S05：LingGuan ZeroGate Agent Model Routing & IO Contract 层
S06：LingGuan ZeroGate Agent Evaluation, Drift Guard, Memory & Human Lifecycle Pack
```

新增入口：

```text
portable_delivery/LINGGUAN_STAGE4_AGENT_GROUP_ARCHITECTURE.md
portable_delivery/DATATIDESCOUT_AGENT_SPEC.md
portable_delivery/GAME_THEORY_REVIEWER_SPEC.md
portable_delivery/LINGGUAN_MULTI_AGENT_SIMULATION_REPLAY.md
portable_delivery/LINGGUAN_AGENT_MODEL_AND_IO_TUNING.md
portable_delivery/LINGGUAN_AGENT_EVALUATION_DRIFT_MEMORY_LIFECYCLE.md
portable_delivery/HUMAN_LIFECYCLE_RUNBOOK.md
memory_system/registry/agent_model_routing.json
memory_system/registry/agent_io_contracts.json
memory_system/registry/agent_memory_contracts.json
memory_system/registry/agent_evaluation_rubric.json
memory_system/registry/drift_guard_rules.json
memory_system/registry/audit_and_release_gates.json
scripts/replay_simulation.py
```


---

## 9. 尚未完成 / 不应误判为完成

```text
1. 远端宪法仓库 Stage 4 草案位于 `_remote_work/human-ai-symbiosis-constitution/`，尚未在远端正式提交 / 推送。
2. script_registry.json 仍为空，尚未接入真实后台脚本。
3. events/*.jsonl 仍为空，尚未产生真实 dispatch / submission / data_quality / script_runs 事件。
4. latest_data_status 仍为 no_live_data，不可用于真实 TRADE_LOCK。
5. current_watchlist_state 没有冻结候选池，不可用于真实 TRADE_LOCK。
6. active_strategy_context 没有 live 策略版本，不可用于真实 TRADE_LOCK。
7. 旧 memory/ 工作层只完成迁移计划，尚未执行内容迁移。
8. 复盘升级链 daily_diff → bone_chips → sample_validation → patterns 尚未打通。
9. 后台脚本编排治理任务尚未建立。
10. 历史已暴露 GitHub PAT/key 的轮换或废弃，需要用户在单独安全窗口处理。
```

---

## 10. 下一步建议

### 10.1 最小下一步

```text
更新 memory_system/registry/script_registry.json，登记真实脚本生命周期。
```

只登记：

```text
script_id
path
purpose
allowed_modes
owner_layer
status
version
last_verified_at
forbidden_uses
```

不直接运行脚本，不调用外部 API，不写交易数据。

### 10.2 后续顺序

```text
1. 登记 script_registry.json。
2. 在明确授权下执行首批脚本健康检查。
3. 追加 script_runs.jsonl 事件。
4. 由 Data-Element 生成 data_quality.jsonl 五维质量事件。
5. 若数据质量可用，再考虑冻结 watchlist 和 frozen_input_hash。
6. 先做 TRADE_LOCK 模拟演练，再考虑真实主路径。
```

---

## 11. 当前最小恢复入口

后续新窗口只需先读：

```text
README_INDEX.md
DELIVERY_PACKAGE.md
memory_system/state/current_run_mode.json
memory_system/state/latest_data_status.json
AGENT_CAPABILITY_PACKAGES.md
```

然后按当前 run mode 决定能做什么、不能做什么。

---

## 12. 衰减区继续方式

如果用户进入人脑衰减区，可使用：

```text
继续：按 README_INDEX.md 的下一步最小动作推进。需要授权时只给一个授权点。
```

当前建议的单点动作是：

```text
只登记 script_registry.json，不运行真实脚本，不调用外部 API，不写真实交易数据。
```
