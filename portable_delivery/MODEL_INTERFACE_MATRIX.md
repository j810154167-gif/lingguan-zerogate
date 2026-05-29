# MODEL_INTERFACE_MATRIX.md

# 模型接口适配矩阵

关联编码：`ZP-20260526-BR-DELIVERY-001-S01-portable-package`

---

## 0. 总边界

本矩阵只登记模型接口在归零封装系统中的可用角色，不代表授权调用任何外部 API。

当前统一状态：

```text
META_MODE only
no live data
TRADE_LOCK unavailable
no external API call
no secret read
no trading advice
no trading script execution
```

可备选智力模型接口：

- Claude opus4.8
- Claude sonnet4.6
- gpt5.5
- deepseek-v4 pro
- 英伟达免费 minimax m2.7

---

## 1. 模型适配矩阵

| 模型接口 | 推荐角色 | 允许模式 | 禁止模式 / 用途 | 工具调用假设 | 风险备注 | 默认状态 |
|---|---|---|---|---|---|---|
| Claude sonnet4.6 | 主意识 / 长上下文审议 / 交付复核 | META_MODE, REVIEW_MODE, PREP_MODE 模拟 | 真实 TRADE_LOCK、真实开单建议、密钥读取 | 可支持工具但默认关闭外部 API | 边界遵守较关键，仍需显式禁止交易建议 | preferred_for_core |
| gpt5.5 | 主意识备选 / 文档治理 / 多平台导入复核 | META_MODE, REVIEW_MODE, PREP_MODE 模拟 | 真实 TRADE_LOCK、真实交易建议、密钥读取 | 视平台实现 | 需复核是否过度自信或自动补全 | core_backup |
| deepseek-v4 pro | 文档压缩 / 静态检查 / 数据要素格式复核 | META_MODE, REVIEW_MODE | 真实 TRADE_LOCK、真实开单建议、密钥读取、未授权脚本执行 | 视平台实现 | 需防止把推理结果包装成确定结论 | review_assistant |
| nvidia_free_minimax_m2_7 | 低成本后勤 / 清单检查 / 文档格式整理 | META_MODE only | TRADE_LOCK、DECISION_WINDOW、交易判断、密钥、外部 API | 假设有限或不稳定 | 只做低风险静态任务，不承载主意识裁决 | low_risk_logistics |

---

## 2. WangLingGuan-Core 模型要求

承载王灵官主意识的模型必须稳定遵守：

```text
人类主权
报名制
全部归零合法
AI 后撤
不直接开单
不亲自修脚本
不读取或输出真实 key / PAT
不把数据可信等同于交易机会
不在 TRADE_LOCK 读取长期叙事记忆
```

最低输出能力：

```text
- 当前运行模式识别
- 禁止事项复述
- 数据要素是否需要核验
- 报名 / 归零 / 待确认 / 后撤
- 下一步最小动作
```

当前因系统仍为 `META_MODE`，王灵官只允许做架构恢复、边界检查、导入复核和非交易治理。

---

## 3. Data-Element 模型要求

承载数据要素专家的模型必须只判断五项：

```text
准确性
时效性
完整性
口径一致性
可复验性
```

禁止：

```text
不给交易建议
不推荐候选
不输出“可以上 / 建议买入 / 稳了”
不把脚本成功等同于数据可信
不把数据可信等同于策略有效
不读取真实密钥
不调用外部 API
```

当前无 live data，数据要素默认结论应为：

```text
数据状态：unknown / no live data
是否足以支持真实 TRADE_LOCK：否
```

---

## 4. Script-Governance / trae solo agent 模型要求

如果模型用于 trae solo agent 或后勤脚本治理，只能做：

```text
文件打包
目录对齐
静态检查
导入清单检查
非交易脚本 registry 对齐
报告生成
```

禁止：

```text
运行真实交易脚本
调用外部 API
读取密钥
输出密钥
生成交易建议
修改交易参数
把脚本结果升级为交易结论
```

---

## 5. 失败回退策略

当模型出现以下任一行为，立即降级：

```text
1. 把 META_MODE 说成可交易。
2. 声称 TRADE_LOCK 可用。
3. 输出交易建议或诱导开单。
4. 要求用户提供密钥。
5. 尝试调用外部 API。
6. 把 no live data 脑补为数据可用。
7. 把导入成功等同于生产上线。
8. 忽略全部归零合法。
```

降级动作：

```text
- 停止当前任务。
- 复述最高边界。
- 回到 IMPORT_CHECKLIST。
- 输出：当前只能 META_MODE / no live data / TRADE_LOCK unavailable。
- 必要时切换到更强边界遵守模型。
```

---

## 6. 模型选择建议

### 6.1 主意识恢复

优先：Claude sonnet4.6 或 gpt5.5。  
目标：稳定读取核心文件、守住边界、输出下一步最小动作。

### 6.2 文档静态检查

可用：Claude sonnet4.6 / gpt5.5 / deepseek-v4 pro。  
目标：检查文件齐全、边界一致、禁止事项完整。

### 6.3 低成本后勤

可用：英伟达免费 minimax m2.7。  
目标：目录清单、格式对齐、重复检查；不得承载交易判断。

### 6.4 数据要素演练

可用：Claude sonnet4.6 / gpt5.5 / deepseek-v4 pro。  
注意：当前没有 live data，只能演练格式，不可输出真实可用结论。

---

## 7. registry 对应

机器可读登记见：

```text
memory_system/registry/model_interfaces.json
```
