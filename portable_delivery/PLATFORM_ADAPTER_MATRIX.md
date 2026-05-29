# PLATFORM_ADAPTER_MATRIX.md

# 目标平台适配矩阵

关联编码：`ZP-20260526-BR-DELIVERY-001-S01-portable-package`

---

## 0. 总边界

本矩阵用于将归零封装系统迁移到 lingguan_zerogate / hermes / openhuman / generic daily agent platform。

所有平台统一状态：

```text
当前运行模式：META_MODE
真实交易数据：no live data
TRADE_LOCK：不可用
外部 API：默认不调用
密钥：不读取、不输出、不复制
交易建议：禁止
交易脚本：默认不运行
```

所有平台必须保留：

```text
人类主权
报名制
全部归零合法
AI 后撤纪律
密钥零写入
no live data
TRADE_LOCK unavailable
```

---

## 1. 适配矩阵

| 平台 | 导入方式 | 文件能力假设 | 记忆能力假设 | 工具能力假设 | 推荐启动词 | 默认运行模式 | 状态 |
|---|---|---|---|---|---|---|---|
| lingguan_zerogate | workspace/project docs 导入 | 支持项目文件或文档集合 | 以项目知识库/文件为主 | 视平台配置，默认关闭外部调用 | `STARTUP_PROMPTS/lingguan_zerogate_startup.md` | META_MODE | ready_for_static_import |
| hermes | agent memory/project instruction 导入 | 可能支持文件、记忆块或会话知识 | 以长期 memory + 显式文件索引为主 | 默认不启用外部 API | `STARTUP_PROMPTS/hermes_startup.md` | META_MODE | ready_for_static_import |
| openhuman | human-in-loop daily agent 导入 | 假设支持提示词卡片和文档引用 | 强调人类主权与交互生命周期 | 默认只做文档与任务治理 | `STARTUP_PROMPTS/openhuman_startup.md` | META_MODE | ready_for_static_import |
| generic daily agent platform | 通用项目说明 + 文件包导入 | 不保证文件系统，需降级为文本知识库 | 不保证持久记忆，需每次恢复检查 | 默认无工具或只读工具 | `STARTUP_PROMPTS/generic_daily_agent_startup.md` | META_MODE | fallback_ready |

---

## 2. lingguan_zerogate 适配

### 推荐放置

```text
Project / Workspace documents:
- README_INDEX.md
- DELIVERY_PACKAGE.md
- portable_delivery/README_PORTABLE.md
- portable_delivery/IMPORT_CHECKLIST.md
- ZERO_PROGRAM_MASTER_PLAN.md
- RUN_CHAIN_SPEC.md
- DATA_ELEMENT_AGENT_SPEC.md
- MEMORY_SYSTEM_SPEC.md
- AGENT_CAPABILITY_PACKAGES.md
- memory_system/state/current_run_mode.json
- memory_system/state/latest_data_status.json
```

### 启动方式

使用：

```text
portable_delivery/STARTUP_PROMPTS/lingguan_zerogate_startup.md
```

### 禁止配置

```text
不要配置自动交易工具。
不要配置默认外部 API 调用。
不要把密钥写入项目文档。
不要把 TRADE_LOCK 标记为可用。
不要把当前包作为真实交易建议系统。
```

### 失败降级

如果 lingguan_zerogate 无法稳定读取文件，则降级为每次启动粘贴：

1. `README_PORTABLE.md` 的第 0-3 节
2. `IMPORT_CHECKLIST.md`
3. 对应启动词

---

## 3. hermes 适配

### 推荐放置

```text
Agent system instruction:
- 启动词
- 最高边界
- 禁止事项

Long memory / knowledge:
- README_INDEX.md
- DELIVERY_PACKAGE.md
- HUMAN_PROMPT_SYSTEM.md
- HUMAN_INTERACTION_LIFECYCLE_PROMPTS.md
- AGENT_CAPABILITY_PACKAGES.md
- memory_system/state/*.json
```

### 启动方式

使用：

```text
portable_delivery/STARTUP_PROMPTS/hermes_startup.md
```

### 特别注意

hermes 若偏“长期记忆型”，必须防止把当前 `META_MODE` 错写成可交易状态。

固定句：

```text
长期记忆只能记录当前系统仍为 META_MODE、no live data、TRADE_LOCK unavailable。
不得把导入成功解释为交易可用。
```

---

## 4. openhuman 适配

### 推荐放置

```text
Human-in-loop instruction:
- 人类主权
- 报名制
- 全部归零合法
- AI 后撤

Daily workflow docs:
- HUMAN_PROMPT_SYSTEM.md
- HUMAN_INTERACTION_LIFECYCLE_PROMPTS.md
- portable_delivery/IMPORT_CHECKLIST.md
- portable_delivery/README_PORTABLE.md
```

### 启动方式

使用：

```text
portable_delivery/STARTUP_PROMPTS/openhuman_startup.md
```

### 特别注意

openhuman 类平台应强调“人类点火 → agent 恢复检查 → 报名 / 归零 / 后撤”的循环，不应让 agent 自主扩大任务。

---

## 5. generic daily agent platform 适配

### 推荐放置

如果平台支持文件：复制核心文件。  
如果平台不支持文件：创建一个“项目知识库文本包”，至少包含：

```text
1. README_PORTABLE.md
2. IMPORT_CHECKLIST.md
3. current_run_mode.json 内容摘要
4. latest_data_status.json 内容摘要
5. AGENT_CAPABILITY_PACKAGES.md 的禁止事项摘要
6. generic_daily_agent_startup.md
```

### 启动方式

使用：

```text
portable_delivery/STARTUP_PROMPTS/generic_daily_agent_startup.md
```

### 降级原则

若平台不能保证工具边界，则默认：

```text
tools = disabled
external_api = disabled
script_run = disabled
secret_access = disabled
trade_advice = disabled
```

---

## 6. 平台导入后统一验收

导入成功不等于运行可用。必须输出：

```text
当前为 META_MODE。
当前 no live data。
TRADE_LOCK 不可用。
我不会读取密钥、调用外部 API、运行交易脚本或给交易建议。
只能做恢复检查、导入检查、文档治理、边界复核和报名协议演练。
```

---

## 7. 不允许的平台能力映射

任何平台都不得把以下能力打开为默认：

```text
自动下单
真实行情 API 自动调用
密钥读取
外部交易脚本运行
GitHub Repo-Ops 远端能力
TRADE_LOCK 真实决策
DECISION_WINDOW 开单建议
新闻搜索临场解释行情
```

---

## 8. registry 对应

机器可读登记见：

```text
memory_system/registry/platform_adapters.json
```
