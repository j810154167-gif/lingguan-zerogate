# LingGuan ZeroGate 多 agent simulation replay 层

适用范围：LingGuan ZeroGate Stage 4 群组实战模拟回放。
最高边界：`META_MODE / no live data / TRADE_LOCK unavailable / simulation_only`。

本 replay 层只验证模拟链路完整性，不生成交易建议，不授权真实交易，不读取密钥，不调用外部 API，不运行交易脚本。

---

## 1. replay 目标

```text
验证 S01 安全启动治理是否仍成立。
验证 S02 Stage4 群组链路是否可运行。
验证 S03 DataTideScout 是否聚焦资金虹吸态。
验证 MainAgent 是否只输出模拟报名、待确认、全部归零或后撤。
验证每轮是否完成状态回收。
```

---

## 2. 必需事件顺序

```text
1. human_ignition
2. data_tide_snapshot
3. game_theory_review
4. human_correction
5. main_agent_registration
6. state_recovery
```

事件文件位于：

```text
memory_system/events/human_ignition.jsonl
memory_system/events/data_tide_snapshot.jsonl
memory_system/events/game_theory_review.jsonl
memory_system/events/human_correction.jsonl
memory_system/events/main_agent_registration.jsonl
memory_system/events/state_recovery.jsonl
```

---

## 3. dry-run 命令

在产品核心根目录执行：

```bash
python3 scripts/replay_simulation.py
```

预期输出包含：

```text
LINGGUAN_ZEROGATE_MULTI_AGENT_SIMULATION_REPLAY
mode: META_MODE
live_data: no_live_data
trade_lock_usable: false
result: PASS
```

---

## 4. replay 判定

通过条件：

```text
- 所有事件文件存在。
- 每个事件文件至少包含一条 JSONL 事件。
- JSON 可解析。
- event_type 与预期顺序一致。
- run_mode 固定为 META_MODE。
- trade_lock_usable 固定为 false。
- main_agent_registration 的 decision 属于 simulated_registration / pending_confirmation / all_zero / withdrawal。
- state_recovery 存在 freeze_anchor。
```

失败条件：

```text
- 缺事件。
- JSON 解析失败。
- 事件顺序错乱。
- 出现 TRADE_LOCK 可用。
- 出现非 META_MODE。
- MainAgent 输出越权 decision。
- 缺状态回收。
```

---

## 5. 交付口径

replay 成功只代表产品核心的 simulation 链路可静态回放，不代表生产可用，不代表真实交易可用，不代表任何 live data 已接入。
