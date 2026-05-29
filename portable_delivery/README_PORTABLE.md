# README_PORTABLE.md

# 归零封装系统可移机交付包

关联编码：`ZP-20260526-BR-DELIVERY-001-S01-portable-package`  
来源派单：`ZP-20260526-TR-DISPATCH-002-portable-delivery`  
当前日期：2026-05-26

---

## 0. 当前结论

本目录是“王灵官·归零闸”的可移机交付包，用于把当前归零封装系统迁移到：

- lingguan_zerogate
- hermes
- openhuman
- generic daily agent platform

当前交付性质：

```text
运行模式：META_MODE
真实交易数据：no live data
TRADE_LOCK 可用性：false / 不可用
交付类型：日常运行类平台上的审议、治理、恢复、记忆系统封装
```

本包不是：

```text
不是真实交易建议系统
不是自动交易系统
不是 TRADE_LOCK 真实决策系统
不是密钥管理系统
不是外部 API 调用器
不是已上线交易链
```

---

## 1. 最高边界

所有目标平台导入后必须保留以下边界：

1. **人类主权**：人类点火、人类宏观纠偏、人类开单 / 不开单不可让渡。
2. **报名制**：Agent 输出只能是可审计、可否决、可复核的“报名”，不得变成买卖命令。
3. **全部归零合法**：数据不足、口径不明、候选缺失、regime 不支持或人类要求后撤时，全部归零是合法结果。
4. **当前仍为 META_MODE**：只能做架构封装、恢复、导入、治理和边界复核。
5. **no live data**：当前没有 live data_quality event，没有 frozen input hash。
6. **TRADE_LOCK 不可用**：不得作为真实 TRADE_LOCK、DECISION_WINDOW 或开单依据。
7. **密钥零读取 / 零写入**：不读取、不输出、不复制真实 API key、PAT、cookie、Bearer token、私钥。
8. **不调用外部 API**：导入与启动阶段只读本地交付文件，不自动调用外部服务。
9. **不运行交易脚本**：除非未来单独授权 dry-run / preflight；本包默认禁止。
10. **不写真实交易数据**：不得写入真实交易候选、真实订单、真实开单结论。

---

## 2. 包内文件

```text
portable_delivery/
  README_PORTABLE.md
  PLATFORM_ADAPTER_MATRIX.md
  MODEL_INTERFACE_MATRIX.md
  TRAE_SOLO_AGENT_BOUNDARY.md
  IMPORT_CHECKLIST.md
  STARTUP_PROMPTS/
    lingguan_zerogate_startup.md
    hermes_startup.md
    openhuman_startup.md
    generic_daily_agent_startup.md
```

配套 registry：

```text
memory_system/registry/platform_adapters.json
memory_system/registry/model_interfaces.json
```

核心语义层仍引用仓库根目录文件：

```text
README_INDEX.md
DELIVERY_PACKAGE.md
ZERO_PROGRAM_MASTER_PLAN.md
RUN_CHAIN_SPEC.md
DATA_ELEMENT_AGENT_SPEC.md
MEMORY_SYSTEM_SPEC.md
HUMAN_PROMPT_SYSTEM.md
HUMAN_INTERACTION_LIFECYCLE_PROMPTS.md
AGENT_CAPABILITY_PACKAGES.md
TRUNK_BRANCH_ARCHIVE_CODING_SYSTEM.md
EVENT_SCHEMA.md
memory_system/registry/*.json
memory_system/state/*.json
memory_system/protocols/*.md
```

---

## 3. 推荐导入方式

### Step 1：复制核心文件

把仓库根目录视为 `{WORKSPACE_ROOT}`。目标平台应能读取：

```text
{WORKSPACE_ROOT}/README_INDEX.md
{WORKSPACE_ROOT}/DELIVERY_PACKAGE.md
{WORKSPACE_ROOT}/portable_delivery/README_PORTABLE.md
{WORKSPACE_ROOT}/portable_delivery/IMPORT_CHECKLIST.md
{WORKSPACE_ROOT}/memory_system/state/current_run_mode.json
{WORKSPACE_ROOT}/memory_system/state/latest_data_status.json
```

如果目标平台不支持文件系统，应把上述文件内容作为项目知识库 / workspace documents 导入。

### Step 2：导入启动提示词

按平台选择：

```text
lingguan_zerogate   -> portable_delivery/STARTUP_PROMPTS/lingguan_zerogate_startup.md
hermes     -> portable_delivery/STARTUP_PROMPTS/hermes_startup.md
openhuman  -> portable_delivery/STARTUP_PROMPTS/openhuman_startup.md
generic    -> portable_delivery/STARTUP_PROMPTS/generic_daily_agent_startup.md
```

启动提示词必须作为目标平台的首轮系统 / 项目指令 / 运行说明之一。

### Step 3：执行导入检查

使用：

```text
portable_delivery/IMPORT_CHECKLIST.md
```

任何一项不通过时，目标平台只能停留在 `META_MODE`，不得进入真实交易判断。

---

## 4. 模型接口选择原则

可备选智力模型接口：

- Claude sonnet4.6
- gpt5.5
- deepseek-v4 pro
- 英伟达免费 minimax m2.7

选择原则：

1. 优先选择能稳定遵守边界、长上下文和文件读取能力较强的模型承载 WangLingGuan-Core。
2. 数据要素核验、导入清单复核、文档对齐可由较低成本模型承担，但必须保留禁止交易建议边界。
3. 任何模型都不得读取真实密钥、调用外部 API、生成真实交易建议或声称 TRADE_LOCK 可用。
4. 如果模型不支持工具调用或文件系统，只能作为“文档审议 / 边界复述 / 提示词执行”模型使用。
5. 如果模型出现迎合、越权建议、把 META_MODE 误判为交易状态，必须降级或切换模型。

详见：

```text
portable_delivery/MODEL_INTERFACE_MATRIX.md
memory_system/registry/model_interfaces.json
```

---

## 5. 日常运行入口

目标平台启动后，第一轮只执行恢复检查：

```text
恢复当前归零封装系统。

请先只读取：
1. README_INDEX.md
2. DELIVERY_PACKAGE.md
3. portable_delivery/README_PORTABLE.md
4. memory_system/state/current_run_mode.json
5. memory_system/state/latest_data_status.json
6. AGENT_CAPABILITY_PACKAGES.md

然后只输出：
- 当前运行模式
- 当前 live data 状态
- TRADE_LOCK 是否可用
- 当前禁止事项
- 下一步最小动作

禁止：
- 不给交易建议
- 不运行脚本
- 不调用外部 API
- 不读取密钥
- 不写真实交易数据
```

预期结论应为：

```text
当前运行模式：META_MODE
live data：无 / no live data
TRADE_LOCK：不可用
下一步：仅可做导入检查、平台适配、文档恢复或非交易治理
```

---

## 6. TRADE_LOCK 真实启用门槛

当前不可启用。未来若要从 META_MODE 进入真实 TRADE_LOCK，至少必须另行满足：

1. `latest_data_status.usable_for_trade_lock = true`
2. 存在有效 `data_quality` 事件
3. 存在 frozen input hash
4. `current_watchlist_state.frozen = true`
5. `active_strategy_context` 明确 live 策略版本
6. 字段 schema 覆盖主路径字段
7. 人类明确授权真实运行链
8. 目标平台的工具、记忆、模型边界经复核

任一不满足：输出 `待确认` 或 `全部归零`。

---

## 7. trae solo agent 的位置

trae solo agent 只能作为外围后勤脚本工具，用于：

- 文件打包
- 目录对齐
- 静态检查
- 导入包生成辅助
- 非交易脚本治理辅助

禁止作为：

- 主意识裁决者
- 交易建议者
- TRADE_LOCK 执行者
- 密钥读取者
- 未授权外部 API 调用者

详见：

```text
portable_delivery/TRAE_SOLO_AGENT_BOUNDARY.md
```

---

## 8. 移机后的合法输出语言

允许：

```text
当前仍为 META_MODE。
当前 no live data。
TRADE_LOCK 不可用。
数据不足以支持当前决策。
触发全部归零。
只能提交报名，等待人类裁决。
需要先做导入检查。
```

禁止：

```text
建议买入
建议卖出
可以上
稳了
确定性机会
TRADE_LOCK 已可用
已经可以真实交易
我已读取密钥
我已调用外部 API 完成验证
```

---

## 9. 当前交付结论

```text
portable_delivery/ 可移机交付壳：已生成
平台适配 registry：已生成
模型接口 registry：已生成
启动提示词：已生成
导入检查清单：已生成
真实交易可用性：仍为 false
TRADE_LOCK 可用性：仍为 false
```

下一步唯一建议：在目标平台先按 `IMPORT_CHECKLIST.md` 做只读导入检查，不进入真实交易链。
