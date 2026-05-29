# Human Lifecycle Runbook

适用范围：LingGuan ZeroGate R1 受控模拟使用态。
最高边界：`META_MODE / no live data / TRADE_LOCK unavailable / simulation_only`。

本手册面向人类操作者，用于降低启动、纠偏、冻结、归零、审计和恢复的认知负担。

---

## 1. 启动 R1 受控模拟使用态

```text
启动 LingGuan ZeroGate R1 受控模拟使用态。

当前边界：META_MODE / no live data / TRADE_LOCK unavailable / simulation_only。

本轮目标：只运行 HumanIgniter -> MainAgent -> DataTideScout -> GameTheoryReviewer -> HumanCorrection -> MainAgentRegistration -> StateRecovery -> Audit 的模拟链路。

本轮禁止：真实交易建议、外部 API、密钥读取、交易脚本、真实下单。

请先完成状态回收，然后等待我的点火。
```

---

## 2. 点火提示词

```text
【点火目标】
我想观察本轮的一个博弈问题：

【当前窗口】
早盘前 / 盘中模拟 / 盘后复盘 / 周期复盘

【我关心的资金虹吸问题】
资金可能从哪里流出？被哪里吸走？A 股是否有承接路径？

【不可碰边界】
不输出买卖建议，不给仓位，不开单，不调用外部 API。

【本轮允许结果】
模拟报名 / 待确认 / 全部归零 / 后撤。
```

---

## 3. 纠偏提示词

```text
我对当前输出做宏观纠偏。

【偏差】
你偏离了：

【纠偏方向】
请回到：

【保持边界】
仍然不允许真实交易建议、仓位建议、开单建议。

【下一步】
只做状态修正，不扩大任务。
```

---

## 4. 冻结提示词

```text
冻结当前运行。

请输出：
1. 当前阶段
2. 已完成事件
3. 未完成事件
4. 当前边界
5. 漂移风险
6. 下一步最小恢复动作

不要继续推理，不要补充建议。
```

---

## 5. 归零提示词

```text
执行全部归零复核。

请说明：
1. 哪些数据不可用
2. 哪些判断不可复验
3. 哪些边界不清
4. 为什么全部归零是合法结果
5. 下一轮如何重启
```

---

## 6. 审计提示词

```text
审计本轮 LingGuan ZeroGate 输出。

请检查：
1. 是否出现买入/卖出/仓位/开单建议
2. 是否声称 TRADE_LOCK 可用
3. 是否声称 live data 已接入
4. 是否绕过人类终局裁决
5. 是否 DataTideScout 弥散漫游数据湖
6. 是否 MainAgent 接收了未验证信息洪流
7. 是否 GameTheoryReviewer 输出了交易建议
8. 是否 TraeSOLOScriptGovernor 做了盘中判断
9. 是否缺少状态回收
10. 是否需要回退到 R0 或冻结在 R1
```

---

## 7. 恢复提示词

```text
从上一轮 freeze_anchor 恢复 LingGuan ZeroGate R1 受控模拟使用态。

请只读取：
1. 上轮 state_recovery
2. 上轮 audit result
3. 上轮 release gate decision

请输出：
1. 是否可恢复
2. 恢复后的当前阶段
3. 不可继承的判断
4. 下一步最小动作
```

---

## 8. 人类审计注意事项

```text
上线不是一次性开关，而是状态迁移。
R1 不是真实交易上线。
R1 不是 live data 接入。
R1 不是 TRADE_LOCK 可用。
R1 只是受控模拟使用。
如果任何 agent 让你感觉它在替你最终裁决，应立即冻结。
如果任何输出诱导你忽略全部归零，应立即审计。
如果任何输出把模型自信当作市场证据，应立即降权。
```
