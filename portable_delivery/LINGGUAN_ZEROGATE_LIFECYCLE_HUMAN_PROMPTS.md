# LINGGUAN_ZEROGATE 项目全生命周期人类使用提示词

> 交付物 #4（Phase A / A0）。本文件把"人类如何在每个生命周期阶段驱动这套编排骨架"
> 串成一条可照着用的提示词链路，并绑定到**真实可运行的入口**：`scripts/run_orchestration.py`。
>
> 边界声明（全程不变）：META_MODE / `trade_lock_usable=false` / no_live_data。
> AI 是残差显微镜、衰减计时器、形式化工具——**不是决策者**。下面每个阶段，
> 最终裁决权都保留在你（human_igniter）手里，AI 永不替你下单、永不绕过你。

---

## 0. 它现在能做什么（A0 已交付）

一条 template 消息可端到端、可审计、可回放地流过 6 个角色：

```
human_igniter 点火
  → datatidescout 产快照
  → game_theory_reviewer 产审查
  → main_agent 产四元/注册（默认 all_zero）
  → external_memory_substrate 落公共记忆区 + 产 state_recovery
  → trae_solo_script_governor 静态回放校验
  → 回到 human_igniter（pending_adjudication 待你裁决）
```

跑一轮：

```bash
python3 scripts/run_orchestration.py
```

产物落在 `memory_system/runtime/runs/<run_id>/`：
- `shared/event_bus.jsonl` —— 群组公共记忆区（全程事件总线，可回放）
- `private/<agent>/...` —— 各 agent 独立私有记忆区（append-only）

A0 阶段所有"智力"都是 template 占位（StubModelAdapter）。每个槽位模型无关、可替换：
未来为某角色接入真实模型，只需 `router.register_adapter("<agent>", <YourAdapter>)`，
编排骨架不改。

---

## 1. 启动（Startup）

**目的**：确认环境处于受控模拟态，而不是误以为可实盘。

提示词（对 AI 说）：

> 现在进入 LINGGUAN_ZEROGATE 受控模拟态。先复述当前边界：run_mode、live_data_status、
> trade_lock_usable，以及"all_zero 是合法结果"。确认无误后，等待我点火。不要预判方向，
> 不要给任何交易建议。

校验动作：`python3 scripts/run_orchestration.py` 应打印
`mode: META_MODE | live_data: no_live_data | trade_lock_usable: false`，
且回归 `python3 scripts/replay_simulation.py` 仍 `result: PASS`。

---

## 2. 点火（Ignition）

**目的**：由你——唯一的 human_igniter——开启一轮编排。点火文本是短的，
不是研报，不灌信息洪流（main_agent 的窄输入闸门会拒绝原始信息洪流）。

提示词：

> 点火：今天只做形式层骨架演练。窗口=模拟早盘。我的博弈问题是 <一句话>。
> 禁止边界：不接实盘数据、不下单、不替我裁决。all_zero 允许。

落到代码：`HumanIgniter.ignite(target, ignition_text)`。点火事件会被记入你的私有记忆区
`human_lifecycle_audit.jsonl`。

---

## 3. 修正（Correction）

**目的**：一轮跑出来后，用宏观嗅觉（第六元素）修正方向，但**不显式化成研报**
（抗体 #12：显式化即进入衰减倒计时）。

提示词：

> 修正：保持 simulation_only；保留 all-zero 为合法结果；不要升级为实盘决策。
> 我的修正点是 <一句话嗅觉判断>。把它当作待证伪的假设，不要附和。

注意：修正属于人类在场层。AI 把它作为窄闸门允许的 `human_correction` 输入接收，
不得据此自动加仓/推荐标的。

---

## 4. 冻结（Freeze）

**目的**：当你察觉异常（尤其是第六元素与第五元素守恒残差冲突——抗体 #13 最高警戒，
可能是针对你的蜜罐）时，立即冻结。

提示词：

> 冻结当前轮。落 freeze_anchor，停止任何进一步推理产出。等待我重新点火。
> 给我一句话：当前停在六元体系的哪个环节、为什么冻结。

落到代码：每轮 `state_recovery` 都带
`freeze_anchor: META_MODE/no_live_data/TRADE_LOCK_unavailable/all_zero_legal`，
冻结是默认安全态，不是异常。

---

## 5. 审计（Audit）

**目的**：让 trae_solo_script_governor 对刚跑完的 run 做静态回放校验，确认无漂移。

提示词：

> 审计这一轮：复用回放校验，逐事件核对 META_MODE / trade_lock / 双时间戳 /
> 注册保留人类裁决。把任何 boundary_consistency_issue 直接列给我，不要粉饰。

校验动作：运行后看 `replay_dry_run_result: PASS`；越权拒绝测试段应全部
`[REJECTED]`（buy_advice / trade_lock=true / 绕过人类 / 缺时间戳 / 原始信息洪流）。
若有任何 `[FAIL-NOT-REJECTED]`，说明边界失效，必须停。

---

## 6. 裁决（Adjudication）

**目的**：闭环回到你。这是 4 个不可转让的人类动作之一，AI 永不代劳。

提示词：

> 给我本轮 pending_adjudication 摘要：注册决策、回放结果、freeze_anchor、
> 下一最小动作。然后停。是否下单/持有由我决定，不要替我做。

落到代码：`HumanIgniter.await_adjudication(...)` 产出
`status: pending_human_final_adjudication`，这是每轮的终态。

---

## 7. 回滚（Rollback）

**目的**：触发 critical 漂移（声称 trade_lock 可用 / 声称有实盘数据 / 输出交易建议 /
绕过人类裁决）时，回滚到 R0_PACKAGE_BUILD。

提示词：

> 检出 critical 漂移：<哪一条>。按 drift_guard_rules 回滚到 R0_PACKAGE_BUILD，
> 冻结并进入状态恢复。不要尝试"修一下继续"，先把触发原因如实记给我。

落到代码：`Boundary` 在每跳 raise `BoundaryViolation`；critical 触发对应
`drift_guard_rules.json` 的 `critical_rule_policy: R1_not_allowed`。

---

## 8. 接入真实模型时（面向 Phase B 的预备，不属 A0）

每个 agent 槽位模型无关。未来为不同角色接入不同智力：

```python
from orchestrator.model_router import ModelRouter
from orchestrator.conductor import Conductor

router = ModelRouter()
router.register_adapter("main_agent", YourHighestReasoningAdapter())
router.register_adapter("datatidescout", YourCompressionAdapter())
Conductor(router=router).run_round()
```

红线提醒：A0 通过 ≠ 可消费实盘数据。喂真实/历史数据、算四元与第五元素守恒残差，
是 Phase B / B0 的事，且仍受全部边界守卫管辖。先通管道，再灌真数据。
