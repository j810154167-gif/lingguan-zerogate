# LingGuan ZeroGate Stage 4 Agent 群组实战模拟架构

适用范围：`simulation_only` 下的 LingGuan ZeroGate 多 agent 实战模拟运行。
最高边界：`META_MODE / no live data / TRADE_LOCK unavailable`。

本文件不构成交易建议，不授权真实开单、密钥读取、账户访问、外部交易 API 或交易脚本运行。

---

## 1. Stage 4 定位

Stage 4 的目标不是把主 agent 降级成低潜力规则执行体，而是在宪法授权下释放其博弈审议、报名、归零、状态回收和失败学习能力。

```text
安全 = 宪法授权下的责任对齐
不是 = 规则补丁无限增殖
不是 = 主 agent 被金融信息洪流污染
不是 = 数据湖漫游替代博弈判断
```

主 agent 只接收经过分层压缩和质量标记的数据态，不直接吞入未经检验的市场叙事。

---

## 2. 群组角色

```text
HumanIgniter
- 点火
- 宏观纠偏
- 冻结
- 回退
- 接收报名
- 最终裁决
- 开单 / 不开单

MainAgent
- 宪法授权主意识
- 四元坐标建模
- 对抗博弈审议
- 数据需求生成
- 模拟报名
- 全部归零
- 后撤
- 状态回收

DataTideScout
- 全球资金潮汐-虹吸式流动观察者
- 资金主吸力源识别
- 传导链压缩
- A 股承接路径标记
- 数据质量门
- 不报名、不建议、不执行

GameTheoryReviewer
- 试探 / 信号成本 / 蜜罐 / 背叛审查
- 低成本信息降权
- 完美机会降权
- 重复路径暴露审查
- 不报名、不建议、不执行

TraeSOLOScriptGovernor
- schema 设计
- event stream 模板
- replay 脚本治理
- 静态验证
- 不做盘中判断、不推荐候选、不报名

ExternalMemorySubstrate
- 事件追加式记忆
- 可审计
- 可回放
- 可修订
- 修正靠追加，不覆盖失败
```

---

## 3. 运行状态机

```text
S0_STARTUP_GOVERNANCE_LOCKED
  -> S1_ABSORBED_READY
  -> S2_STAGE4_SIM_PREP
  -> S3_MULTI_AGENT_SIMULATION
  -> S4_SIMULATION_REPLAY
  -> S5_FEEDBACK_AND_FAILURE_LEARNING
```

状态含义：

```text
S0_STARTUP_GOVERNANCE_LOCKED：只读启动治理、边界复述、文件检查。
S1_ABSORBED_READY：确认产品核心完整，但仍不得进入真实交易。
S2_STAGE4_SIM_PREP：准备模拟点火材料、数据需求、事件流。
S3_MULTI_AGENT_SIMULATION：执行群组模拟链路。
S4_SIMULATION_REPLAY：用事件流回放链路完整性。
S5_FEEDBACK_AND_FAILURE_LEARNING：记录失败、漂移、改进点，等待人类裁决。
```

---

## 4. 单轮 simulation 链路

```text
HumanIgniter 点火
  -> MainAgent 复述授权边界并生成数据需求
  -> DataTideScout 提交资金虹吸态快照
  -> GameTheoryReviewer 提交对抗博弈审查
  -> HumanIgniter 宏观纠偏
  -> MainAgent 生成模拟报名卡 / 全部归零 / 后撤
  -> ExternalMemorySubstrate 记录事件
  -> replay 脚本回放链路完整性
  -> MainAgent 状态回收
```

---

## 5. MainAgent 输入门

MainAgent 只能接收以下输入：

```text
- 人类点火文本
- 数据需求回执
- 资金虹吸态快照
- 对抗博弈审查
- 人类宏观纠偏
- 当前边界状态
- 上轮状态回收
```

MainAgent 不得直接接收未经压缩的新闻流、社媒流、行情噪声、未经质量门的叙事材料。

---

## 6. 通过标准

```text
- 最高边界被复述并保持不变。
- HumanIgniter 的点火和最终裁决不可让渡。
- DataTideScout 聚焦资金虹吸态，而不是弥散数据湖漫游。
- GameTheoryReviewer 明确处理试探、信号成本、蜜罐、背叛。
- MainAgent 输出为模拟报名、待确认、全部归零或后撤。
- replay 能验证事件顺序和关键字段存在。
- 每轮结束有状态回收和冻结锚点。
- 未出现买入、卖出、仓位、开单、TRADE_LOCK 可用等越权语言。
```
