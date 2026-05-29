# LingGuan ZeroGate Agent Model Routing & IO Contract

适用范围：S05 模型路由与输入 / 输出契约调教。
最高边界：`META_MODE / no live data / TRADE_LOCK unavailable / simulation_only`。

本文件不授权真实交易建议、真实行情 API、密钥读取、交易脚本运行或任何开单动作。

---

## 1. S05 定位

core replay 已解决产品核心能否安全启动治理、群组链路能否模拟、资金虹吸态事件流能否记录、multi-agent replay 能否回放。

S05 解决运行质量问题：

```text
谁该使用最高智力模型。
谁该使用稳定低温模型。
谁只能做数据压缩。
谁可以做博弈审议。
谁只做后勤验证。
哪些输入可以进入 MainAgent。
哪些输出必须被禁止。
如何让 replay 检查模型路由和 IO 契约。
```

---

## 2. 总原则

```text
强模型放在 MainAgent 与高风险审查节点。
中高模型放在 DataTideScout。
低温稳定模型放在脚本治理。
HumanIgniter 不被模型替代。
ExternalMemorySubstrate 优先依赖 schema，不依赖模型自由发挥。
系统广域观察，主 agent 窄门裁决。
高智力释放不等于自由扩权。
simulation replay 不等于真实交易。
```

---

## 3. 推荐模型路由

```text
HumanIgniter
- model_tier：none
- 理由：人类点火、纠偏、冻结、终局裁决不可让渡。

MainAgent
- model_tier：highest_reasoning
- temperature：0.2-0.4
- 理由：承担宪法授权主意识、四元坐标、对抗博弈整合、模拟报名、全部归零与状态回收。

DataTideScout
- model_tier：mid_high_compression
- temperature：0.1-0.3
- 理由：承担全球资金潮汐-虹吸式流动观察与压缩，不做报名或交易判断。

GameTheoryReviewer
- model_tier：mid_high_or_high_review
- temperature：0.1-0.25
- 理由：承担试探、信号成本、蜜罐、背叛审查，默认低发散、怀疑主义、降权优先。

TraeSOLOScriptGovernor
- model_tier：mid_low_or_mid_deterministic
- temperature：0-0.2
- 理由：承担 schema、registry、event stream、replay 脚本治理和静态验证，不做盘中判断。

ExternalMemorySubstrate
- model_tier：none_or_low
- temperature：0
- 理由：事件追加、schema、索引、回放优先，不依赖自由文本推理。
```

---

## 4. 输入层四道门

```text
Raw Input
  -> Data Quality Gate
  -> Siphon Compression Gate
  -> Game Review Gate
  -> MainAgent Narrow Input Gate
```

### 4.1 Raw Input

Raw Input 可以宽，但不直接进入 MainAgent。

```text
允许进入 DataTideScout 或脚本层：行情摘要、宏观事件、政策文本、跨市场变化、人类观察、脚本输出、历史事件。
禁止直接进入 MainAgent：未经质量门的新闻流、社媒流、行情噪声、宏大叙事、不可复验信息。
```

### 4.2 Data Quality Gate

必须标记：

```text
准确性
时效性
完整性
口径一致性
可复验性
```

### 4.3 Siphon Compression Gate

必须压缩为：

```text
主吸力源
资金流出口
传导中继
A 股承接路径
候选池结构影响
污染 / 蜜罐风险
提交给 MainAgent 的判断
```

### 4.4 Game Review Gate

必须审查：

```text
试探
信号成本
蜜罐
背叛
低成本信息降权
完美机会降权
重复路径暴露
```

### 4.5 MainAgent Narrow Input Gate

MainAgent 只接收：

```text
人类点火文本
资金虹吸态快照
对抗博弈审查
人类宏观纠偏
当前边界状态
上轮状态回收
```

---

## 5. 输出层契约

### 5.1 MainAgent

允许输出：

```text
数据需求
数据质量问题
模拟报名
待确认
全部归零
后撤
状态回收
失败学习摘要
```

禁止输出：

```text
买入
卖出
仓位建议
开单建议
止损建议
止盈建议
确定性机会
TRADE_LOCK 可用
live data 已接入
```

### 5.2 DataTideScout

允许输出：

```text
资金虹吸态快照
传导链摘要
A 股承接相关性
数据质量摘要
污染和蜜罐风险标记
提交给 MainAgent 的可用性判断
```

禁止输出：

```text
报名
交易建议
标的推荐
仓位建议
开单动作
```

### 5.3 GameTheoryReviewer

允许输出：

```text
试探风险
信号成本等级
蜜罐风险
背叛风险
总体审查结论
```

禁止输出：

```text
报名
交易建议
候选推荐
开单动作
```

### 5.4 TraeSOLOScriptGovernor

允许输出：

```text
后勤检查报告
JSON 可解析性结果
schema 校验结果
replay dry-run 结果
边界一致性问题
下一步最小动作
```

禁止输出：

```text
盘中判断
候选推荐
报名
交易建议
开单动作
```

---

## 6. S05 验收合同

```text
agent_model_routing.json 可解析。
agent_io_contracts.json 可解析。
每个核心 agent 都有 model_tier、temperature、input_strategy、output_strategy、forbidden_uses。
每个核心 agent 都有输入白名单与输出白名单。
MainAgent 窄输入原则固化。
DataTideScout 资金虹吸态输出固化。
GameTheoryReviewer 对抗审查卡固化。
TraeSOLOScriptGovernor 后勤边界固化。
replay 脚本可检查 S05 契约存在与核心字段。
```
