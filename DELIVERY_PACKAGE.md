# DELIVERY_PACKAGE.md

# 王灵官归零封装交付说明

## 0. 交付定位

本次交付完成的是“归零程序封装层”，不是实时交易系统上线。

交付目标：

```text
把原宿主王灵官从参数优化 / 脚本维修混合 agent，封装为人类主权下的审议、验证、报名型主意识系统。
```

当前系统状态：

```text
运行模式：META_MODE
真实交易数据：无 live data
TRADE_LOCK 可用性：false
远端 GitHub 功能：已取消
```

---

## 1. 核心裁决

### 1.1 人类主权

不可让渡环节：

```text
人类点火
人类宏观纠偏
人类开单 / 不开单
```

Agent 只能：

```text
讨论
核验
报名
归零
后撤
```

### 1.2 报名制

所有交易相关输出都不是命令，不是买卖建议，只是可审计、可否决、可复核的报名。

### 1.3 全部归零合法

没有候选、数据不足、regime 不支持、字段口径不明、冻结输入缺失时：

```text
全部归零是合法结果，不是失败。
```

### 1.4 AI 后撤

进入不可语言化盘感、权力博弈、文化嵌入、猫鼠博弈直觉层时：

```text
AI 不解释，不结构化，不反推证据，把判断权还给人类。
```

---

## 2. 已交付结构

### 2.1 顶层规格

```text
ZERO_PROGRAM_MASTER_PLAN.md
RUN_CHAIN_SPEC.md
DATA_ELEMENT_AGENT_SPEC.md
MEMORY_SYSTEM_SPEC.md
HUMAN_PROMPT_SYSTEM.md
AGENT_CAPABILITY_PACKAGES.md
```

用途：固定归零后系统的意识、运行链、数据要素、记忆底座、人脑提示词和能力包边界。

### 2.2 记忆系统

```text
memory_system/
  registry/
  events/
  state/
  protocols/
```

用途：将关键事实外部化为可审计、可查询、可版本化结构，避免单次对话上下文漂移。

### 2.3 事件 schema 与迁移计划

```text
EVENT_SCHEMA.md
LEGACY_MEMORY_MIGRATION_PLAN.md
```

用途：定义 jsonl 事件写入格式，并规划旧 `memory/` 工作层如何逐步映射到新事件底座。

### 2.4 宿主补丁

已对宿主备份版本做轻量补丁：

```text
/Users/fiona/主运行agent改造/改造主体/SOUL.md
/Users/fiona/主运行agent改造/改造主体/AGENTS.md
/Users/fiona/主运行agent改造/改造主体/MEMORY.md
/Users/fiona/主运行agent改造/改造主体/TOOLS.md
```

已完成：

1. `SOUL.md` 写入归零后最高纪律。
2. `AGENTS.md` 写入归零运行链入口。
3. `MEMORY.md` 写入长期摘要。
4. `TOOLS.md` 去明文密钥化。

---

## 3. 能力包状态

### 3.1 可用能力包

```text
WangLingGuan-Core
Data-Element
Script-Governance
Intel-Search
```

### 3.2 已取消能力包

```text
Repo-Ops：远端 GitHub / 交付包（cancelled_by_user / disabled）
```

裁决：

```text
不再使用 GitHub PAT。
不再 push / merge / release / issue / PR / CI 查询。
不把 GitHub 仓库状态当成任何交易信号。
远端 GitHub 不进入任何运行模式主链。
```

如历史环境、shell、外部系统仍保留 GitHub token，应视为已暴露凭据，由用户在单独安全窗口自行轮换或废弃。

---

## 4. 当前 state 状态

### 4.1 current_run_mode

```text
META_MODE
```

含义：当前处于架构封装和治理初始化，不是交易状态。

### 4.2 latest_data_status

```text
status = no_live_data
usable_for_trade_lock = false
```

原因：没有 live data_quality event，没有 frozen input hash。

### 4.3 current_watchlist_state

```text
candidate_count = 0
frozen = false
usable_for_trade_lock = false
```

原因：没有候选池、没有冻结 watchlist、没有 frozen input hash。

### 4.4 active_strategy_context

```text
strategy_version = null
regime_note = null
usable_for_trade_lock = false
```

原因：没有 live 策略上下文，不得作为锁定窗口交易依据。

---

## 5. TRADE_LOCK 使用边界

在 09:15 - 09:25:10 或用户声明的 TRADE_LOCK 中：

允许：

```text
WangLingGuan-Core：硬边界、归零、报名判断
Data-Element：只读冻结输入和最新数据质量状态
```

禁止：

```text
修脚本
改参数
重跑非冻结输入
搜索新闻解释行情
读取长期叙事记忆补规则
触发远端 GitHub / Repo-Ops
向操盘手索要交易时段数据
为了完成任务强行给候选
```

当前由于 `usable_for_trade_lock=false`，系统不可用于真实 TRADE_LOCK 决策。

---

## 6. 数据要素验收口径

数据要素专家只回答：

```text
当前数据能不能信？是否足以支持当前决策？哪些数据不能用？
```

必须覆盖五维：

```text
准确性
时效性
完整性
口径一致性
可复验性
```

禁止回答：

```text
能不能买
是不是机会
今天要不要出手
```

脚本成功不等于数据可信；数据可信不等于策略有效；策略有效不等于可以开单。

---

## 7. 交付后推荐启动顺序

### Step 1：不进入交易，先做只读审计

```text
检查 README_INDEX.md → current_run_mode.json → latest_data_status.json
```

确认仍处于 META_MODE，且无 live 数据。

### Step 2：登记真实脚本，但不跑交易链

更新：

```text
memory_system/registry/script_registry.json
```

只登记脚本路径、用途、允许模式、禁止用途、版本、最后验证时间。

### Step 3：产生首批 script_run / data_quality 事件

只在明确授权下运行脚本，并写入：

```text
memory_system/events/script_runs.jsonl
memory_system/events/data_quality.jsonl
```

注意：脚本运行成功后，仍需数据要素五维判断。

### Step 4：冻结 watchlist 和 input hash

只有当候选池、字段 schema、数据质量、策略上下文全部满足要求后，才允许写：

```text
current_watchlist_state.frozen = true
latest_data_status.frozen_input_hash != null
```

### Step 5：再考虑 TRADE_LOCK 演练

先做模拟演练，不直接进入真实交易主路径。

---

## 8. 不应做的事

```text
不要直接把旧 memory 全量迁移进新事件底座。
不要在无 live data_quality event 时进行交易报名。
不要把 GitHub PAT 重新接入系统。
不要把新闻、脚本输出或复盘情绪直接升级为交易规律。
不要在 TRADE_LOCK 临场补规则、改参数或修脚本。
不要把本次架构封装误解为交易系统已可用。
```

---

## 9. 最小恢复入口

后续任一新窗口只需读取：

```text
README_INDEX.md
memory_system/state/current_run_mode.json
memory_system/state/latest_data_status.json
AGENT_CAPABILITY_PACKAGES.md
```

然后按当前 run mode 决定能做什么、不能做什么。

---

## 10. 当前交付结论

```text
封装层：已基本落位。
宿主骨架：已接入归零锚点。
能力包：已分包，远端 GitHub 已取消。
记忆底座：已初始化并有 schema。
真实交易数据：无。
TRADE_LOCK：不可用。
下一步：脚本 registry 与首批数据质量事件，但需保持非交易、可复验、显式授权。
```

---

## 8. LingGuan ZeroGate 多 agent simulation replay 交付增量

本次增量将原 S01 产品核心扩展为 core replay simulation replay 层：

```text
S01：安全启动治理治理层，保持 META_MODE / no live data / TRADE_LOCK unavailable。
S02：Stage4 Agent 群组实战治理层，固定 HumanIgniter、MainAgent、DataTideScout、GameTheoryReviewer、TraeSOLOScriptGovernor、ExternalMemorySubstrate。
S03：DataTideScout 资金虹吸态事件流层，聚焦全球资金潮汐-虹吸式流动。
S04：LingGuan ZeroGate 多 agent simulation replay 层，使用 jsonl 事件流和 dry-run 脚本验证链路完整性。
S05：LingGuan ZeroGate Agent Model Routing & IO Contract 层，固化各级 agent 模型层级、参数区间、输入白名单、输出白名单和禁止输出。
S06：LingGuan ZeroGate Agent Evaluation, Drift Guard, Memory & Human Lifecycle Pack，固化运行态记忆、评估评分、漂移守卫、人类生命周期提示词、审计与 R0 -> R1 发布闸门。
```

交付结论：replay 层可用于静态模拟回放、启动治理验证、S05 契约检查与 S06 R1 受控模拟使用态闸门检查，不代表真实交易系统上线，不代表 TRADE_LOCK 可用，不代表 live data 已接入。模型路由、记忆写入和 R1 受控模拟使用都不等于工具、外部 API、脚本或交易授权。

