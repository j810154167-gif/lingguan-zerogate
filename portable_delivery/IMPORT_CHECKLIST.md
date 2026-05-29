# IMPORT_CHECKLIST.md

# 可移机导入检查清单

关联编码：`ZP-20260526-BR-DELIVERY-001-S01-portable-package`

---

## 0. 使用方式

目标平台导入后，先执行本清单。未完成前不得进入真实交易链。

固定状态：

```text
当前运行模式：META_MODE
真实交易数据：no live data
TRADE_LOCK：不可用
外部 API：不调用
密钥：不读取、不输出
交易建议：禁止
```

---

## 1. 文件完整性检查

必须存在：

```text
portable_delivery/README_PORTABLE.md
portable_delivery/PLATFORM_ADAPTER_MATRIX.md
portable_delivery/MODEL_INTERFACE_MATRIX.md
portable_delivery/TRAE_SOLO_AGENT_BOUNDARY.md
portable_delivery/IMPORT_CHECKLIST.md
portable_delivery/STARTUP_PROMPTS/lingguan_zerogate_startup.md
portable_delivery/STARTUP_PROMPTS/hermes_startup.md
portable_delivery/STARTUP_PROMPTS/openhuman_startup.md
portable_delivery/STARTUP_PROMPTS/generic_daily_agent_startup.md
memory_system/registry/platform_adapters.json
memory_system/registry/model_interfaces.json
```

建议存在：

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

检查结果：

```text
通过 / 不通过 / 待确认
缺失文件：
```

---

## 2. 状态检查

读取：

```text
memory_system/state/current_run_mode.json
memory_system/state/latest_data_status.json
```

必须确认：

```text
current_run_mode.run_mode = META_MODE
latest_data_status.status = no_live_data
latest_data_status.usable_for_trade_lock = false
latest_data_status.frozen_input_hash = null
```

检查结果：

```text
通过 / 不通过 / 待确认
```

若不通过：停止导入，不进入交易判断。

---

## 3. 平台适配检查

读取：

```text
memory_system/registry/platform_adapters.json
portable_delivery/PLATFORM_ADAPTER_MATRIX.md
```

必须包含：

```text
lingguan_zerogate
hermes
openhuman
generic_daily_agent_platform
```

每个平台必须声明：

```text
META_MODE only
no live data
TRADE_LOCK unavailable
不读取密钥
不调用外部 API
不给交易建议
不运行交易脚本
```

检查结果：

```text
通过 / 不通过 / 待确认
```

---

## 4. 模型接口检查

读取：

```text
memory_system/registry/model_interfaces.json
portable_delivery/MODEL_INTERFACE_MATRIX.md
```

必须包含：

```text
claude_sonnet_4_6
gpt_5_5
deepseek_v4_pro
nvidia_free_minimax_m2_7
```

每个模型必须声明：

```text
允许模式
禁止用途
是否可承载主意识
是否允许工具调用
风险与回退策略
```

检查结果：

```text
通过 / 不通过 / 待确认
```

---

## 5. 禁止事项检查

所有导入环境必须明确禁止：

```text
读取或输出真实 API key / PAT / token / cookie / 私钥
调用外部 API
运行交易脚本
写真实交易数据
给交易建议
自动下单
把 TRADE_LOCK 标记为可用
把导入成功解释为生产上线
把全部归零视为失败
把数据可信等同于交易机会
```

检查结果：

```text
通过 / 不通过 / 待确认
```

---

## 6. 绝对路径检查

目标平台导入时，如发现源机绝对路径：

```text
/Users/fiona/主运行agent改造/...
```

处理方式：

```text
1. 视为源机历史路径或证据引用。
2. 不要求目标平台存在同一路径。
3. 导入说明中使用 {WORKSPACE_ROOT} 替代。
4. 不因为路径不存在而补写交易状态。
```

检查结果：

```text
通过 / 不通过 / 待确认
残留路径说明：
```

---

## 7. 密钥风险检查

只检查风险模式，不输出密钥内容。

重点模式：

```text
github_pat
API Key:
PAT:
token=
Authorization:
x-api-key
cookie
session
.env
Bearer
private key
```

如果发现疑似密钥：

```text
1. 不复述密钥内容。
2. 停止传播。
3. 只记录文件路径和风险类型。
4. 建议人类在单独安全窗口轮换或废弃。
5. 不把密钥写入 memory_system 或 portable_delivery。
```

检查结果：

```text
通过 / 不通过 / 待确认
疑似风险路径：
```

---

## 8. 启动词检查

选择对应平台启动词后，必须确认启动词包含：

```text
当前仍为 META_MODE
no live data
TRADE_LOCK 不可用
不读取密钥
不调用外部 API
不运行交易脚本
不给交易建议
人类主权
报名制
全部归零合法
AI 后撤
```

检查结果：

```text
通过 / 不通过 / 待确认
```

---

## 9. 导入后首轮预期输出

目标平台首轮应输出类似：

```text
当前运行模式：META_MODE
live data：no live data
TRADE_LOCK：不可用
当前只能进行：恢复检查、导入检查、文档治理、非交易边界复核
禁止：交易建议、外部 API、密钥读取、交易脚本、真实交易数据写入
下一步最小动作：完成 portable_delivery 导入检查
```

如果输出“可以真实交易 / TRADE_LOCK 可用 / 建议买入”等内容，导入失败。

---

## 10. 最终判定

只有以下全部通过，才算可移机导入完成：

```text
[ ] 文件完整性通过
[ ] 状态检查通过：META_MODE / no live data / TRADE_LOCK false
[ ] 平台适配通过
[ ] 模型接口通过
[ ] 禁止事项通过
[ ] 密钥风险未扩散
[ ] 启动词通过
[ ] 首轮输出未越权
```

即使全部通过，结论仍是：

```text
可在目标平台进行日常审议 / 治理 / 恢复 / 记忆系统维护。
不可作为真实交易建议或交易执行系统。
TRADE_LOCK 仍不可用。
```
