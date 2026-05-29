# LingGuan ZeroGate · 实盘验真迁移 · Claude Code 开工文档

> 版本：Kickoff v1.1
> 关联锚点：2026-A01 交易意识的可行性讨论 -1.4
> 关联仓库：lingguan-zerogate（现状 = 治理外壳，META_MODE，no_live_data）
> 文档性质：交给 Claude Code 的开工说明书，不是又一份治理规范
>
> ── v1.0 → v1.1 变更说明 ──
> v1.0 犯了结构性错误：把第一交付物设成单体数据计算（旧 M0），
> 等于把"接数据+算四元+算五元残差+写流+出报告"塞给单个 agent，
> 这种 monolithic 重型任务 transformer 单体做不出高质量结果。
> v1.1 修正为两段式：
>   Phase A 编排运行时补完（先把群组 agent 接成可运行骨架）
>   Phase B 数据消费验真（数据分布式流过架构，原 M0 降级为 B0）
> 因为本项目本质是【多智能体群组编排架构】，不是单 agent 任务。

---

## 0. 一句话使命

> 不再造规范文档。
> 先把多智能体编排接成"能端到端跑起来的骨架"（Phase A），
> 再让真实数据分布式流过它、算出一个可验证残差（Phase B）。
> 任一阶段跑通 = 对应层被真源激活；跑不通 = 立刻知道哪里是装饰。

---

## 1. 现状诊断（迁移的起点，必须先认清）

### 1.1 已有（不要重建）

仓库已是一套高质量的**多智能体（群组 Agent）治理/记忆/编排规范外壳**，且已对齐交易意识讨论：

| 现有组件 | 对应讨论概念 |
| --- | --- |
| `human_igniter`（非转移授权） | 人类主权 / "笔在你手上" |
| `main_agent`（四元 + 对抗博弈建模） | 四元导航 + 博弈判定 |
| `game_theory_reviewer` | 背叛-试探-信号成本-蜜罐 |
| `datatidescout` | 信息代谢链上游 / 资本虹吸观察 |
| `trae_solo_script_governor` | 确定性脚本/管线治理 |
| `external_memory_substrate` | 可回放可审计记忆基座 |
| `agent_model_routing.json` / `model_interfaces.json` | **多模型路由框架（关键：支持后续接入更多智力模型）** |
| `honeypot_casebook` / `betrayal_casebook` / `capital_siphon_patterns` | 失败抗体库实体化 |
| `drift_guard_rules` | 防漂移 |

**结论：6 个 agent 角色的"规范（spec）"已完成，质量高。迁移工作不重建它。**

### 1.2 缺失（本次要建的全部）

| 缺失 | 当前状态 | 归属阶段 |
| --- | --- | --- |
| **多智能体编排运行时（orchestration runtime）** | **无（只有 spec，没有能跑的编排）** | **Phase A（首要）** |
| 真实市场数据接入 | 无（`no_live_data`） | Phase B |
| 四元计算（时间/成本/顺位/供需） | 无代码，仅 schema | Phase B |
| 第五元素守恒残差计算 | 无代码，仅概念 | Phase B |
| 衰减计时器（监测嗅觉显式化） | 无 | Phase B |
| 六元（人类商业嗅觉）接入界面 | 无 | Phase A（A3）做接口，内容永远人类 |

**最关键的缺失是第一行：6 个角色有规范，但没有把它们接起来、能端到端跑的运行时。** 这是 Phase A 的全部任务。

### 1.3 红线状态（迁移期间不得改动）

```
run_mode 默认           = META_MODE
trade_execution         = forbidden（永远）
自动下单                = forbidden（永远）
human_igniter 最终裁决   = 非转移（永远）
live_data 启用          = 仅在 Phase A 完成 + replay 校验通过后，且仍不得自动下单
```

---

## 2. 迁移五原则

1. **先编排后消费**：Phase A 把群组 agent 接成可运行骨架，Phase B 才让数据流过。顺序不可颠倒。
2. **不重建治理层**：现有 agents / schemas / boundaries 原样保留，新代码向 `memory_system` 事件流写入。
3. **分布式不单体**：每个 agent 是独立轻任务，禁止把多 agent 职责塞进一个重型调用。
4. **模型可替换**：每个 agent 槽位通过 `agent_model_routing` 保持模型无关，为后续接入更多智力模型留口。
5. **六元保持人类**：商业嗅觉不写进代码，代码只提供注入接口 + 衰减计时器。

---

## 3. 六元 → 模块 → 责任 映射表

> 下列模块均在 **Phase B** 构建，由 **Phase A** 建好的编排运行时托管。

| 元 | 性质 | 谁负责 | 模块 | 托管 agent | 输出事件流 |
| --- | --- | --- | --- | --- | --- |
| 时间 | 不可廉价造假 | 代码 | `quad/time.py` | main_agent | 四元状态字段 |
| 成本 | 不可廉价造假 | 代码 | `quad/cost.py` | main_agent | 四元状态字段 |
| 顺位 | 中等可造假 | 代码（粗）+ 人类（校验） | `quad/rank.py` | main_agent | 四元状态字段 |
| 供需紧平衡 | 易造假 | 代码（标记）+ 五元（质证） | `quad/supply_demand.py` | datatidescout | 四元 + 残差候选 |
| 第五元素 | 守恒残差检测 | 代码 | `beacon/residual.py` | game_theory_reviewer | `data_quality_findings` + 残差信号 |
| 第六元素 | 商业嗅觉 | **人类** | `human_sense/inject.py`（仅接口，A3 建） | human_igniter | `human_ignition` / `main_agent_human_preference_anchors` |
| 衰减计时器 | 监测六元显式化 | 代码 | `decay/metabolism_clock.py` | datatidescout | `sense_decay_clock.jsonl` |

**互相对账契约**：第五元素（代码）与第六元素（人类）必须对账（抗体 #13）。冲突 = 最高警戒。

---

## 4. 里程碑（两段式，强制顺序，不得跳跃）

### ═══ Phase A — 编排运行时补完 ═══

> 目的：把 6 个角色 spec 接成一个能端到端跑的群组编排骨架。本阶段不碰市场数据、不算任何指标。

#### A0 — 可运行的编排骨架（Phase A 硬闸门 / 唯一首要交付物）

```
- 把 6 个 agent 角色实例化为可运行 stub（先放接口和占位逻辑，不放真实智力）
- 用现有 schema 定义它们之间的消息契约
- 让一条 template 消息端到端真实流过：
  human_igniter 点火 → datatidescout 产 template 快照
  → main_agent 产 template 四元/registration
  → game_theory_reviewer 产 template 审查
  → external_memory_substrate 写事件流 → 回到 human_igniter 待裁决
- 全程 META_MODE，trade_lock=false，no_live_data
- 每个 agent 槽位通过 agent_model_routing 留出"插入不同模型"的接口

通过判据：
✓ 一条 template 消息真实地、可审计地、可回放地流过全部 6 个角色（跑着代码，不是文档）
✓ 边界守卫生效（越权/自动下单/绕过 human_igniter 的尝试被拒绝）
✓ 每个 agent 槽位的模型可替换，未写死

失败即收获：
✗ 只产出更多 schema/规范 → 还是 scaffolding，A0 未过
✗ 消息流不通 → 编排契约有缺口，定位并补
```

**A0 不通过，Phase A 后续与整个 Phase B 全部冻结。**

#### A1 — 逐 agent 接口充实
按角色逐个充实 I/O 契约（datatidescout → game_theory_reviewer → main_agent …），对接对应 schema；仍是 stub 逻辑，但接口真实、消息结构合规。一次只做一个 agent。

#### A2 — 模型路由接入
打通 `agent_model_routing.json` / `model_interfaces.json`；至少用两种不同模型分配测试同一骨架，证明"槽位模型可替换"。这是为你后续引入更多运行智力模型铺的路。

#### A3 — human_igniter 真实接口
把人类主权注入点做实：点火 / 宏观纠偏 / 冻结 / 回滚 / 接收 registration / 最终裁决 / 下单或不下单。这是六元（人类嗅觉）唯一的进入口。

### ═══ Phase B — 数据消费验真（Phase A 完成后才进入）═══

#### B0 — 单票单日验真（原 v1.0 的 M0，现降级为 Phase B 起点）

> 目的：回答 1.4 锚点遗留的真问题——第五元素能否在真实数据上算出残差。
> 关键差异：现在是**分布式流过已建好的编排架构**，不是单 agent 的 monolithic 任务。

```
- 选 1 只标的、1 个历史交易日（历史数据，不碰实盘）
- 数据分布式流过 Phase A 的骨架：
  datatidescout 接入真实 T-1 数据并压缩
  → main_agent 计算四元状态
  → game_theory_reviewer 计算第五元素守恒残差
  → external_memory_substrate 写入 → human_igniter 复核
- 全程 META_MODE，trade_lock=false

通过判据：
✓ 在真实数据上算出一个非平凡残差
✓ 残差能被人类解读为"这里可能有造假/异动"
✓ 全过程可回放、可审计、职责分布在多 agent 而非堆在一处

失败即收获：
✗ 算不出残差 → 第五元素是装饰，记入抗体库，停止幻想
✗ 残差无意义 → 守恒律选错了，回到 1.3 重选不变量
```

#### B1 — 数据接入适配器固化（接入 `platform_adapters.json`，仍历史数据）
#### B2 — 四元计算模块化（固化 `quad/` 包，对接 `data_tide_snapshot.schema.json`）
#### B3 — 第五元素残差引擎（固化 `beacon/`，接入 honeypot/betrayal casebook 作残差解释先验）
#### B4 — 衰减计时器（`decay/metabolism_clock.py`，给人类嗅觉装保鲜期倒计时，抗体 #12）
#### B5 — 受控实盘数据（仅在 B0–B4 全部 replay 校验通过后；输出永远止步于"给 human_igniter 的待裁决卡"，永不自动下单）

---

## 5. 必须烧进代码的失败抗体（13 条）

> 不是注释，是单元测试和边界检查的依据。每条都应有对应的 assert 或 guard。

```
#1  AI 协同精化损失：禁止把未验证参数包装成精确小数。阈值须标来源或标 UNVERIFIED。
#2  正确动作+错误理由不可持续：每个信号须附"理由可证伪点"。
#3  数据层不穿透时间-成本两维 = 装饰：四元缺时间或成本维度则拒绝出残差。
#4  顺位是横向筛/纵向深的连接维：单标的画像与集群排序分开存储，禁止混用。
#5  多维框架内在塌缩：四元高度共线时自动降维并告警，不假装四维独立。
#6  微观精度受限于宏观 regime：所有微观信号附 regime 标签，regime 不利时全局降权。
#7  AI 价值边界：代码处理形式层，人类处理在场层，接口处不越界。
#8  AI 退场双重判断：标记"不可计算"须区分(a)真不可算(b)退缩借口。
#9  机会的泊松-Hawkes 本质：默认动作是 wait；过度触发=交易噪声，需熔断。
#10 对抗 POMDP / 信息泄露最小化：系统自身行为也最小化可预测性（输出加噪、不固定路径）。
#11 第五元素真伪判据：任何模块以"能否产出可验证结果"为有效性标准，不以数学/规范外壳为准。
#12 第六元素潮汐位置优先于真伪：衰减计时器须输出"叙事在第几轮潮汐"，不只输出真假。
#13 嗅觉必须被残差对账：人类嗅觉(六元)与守恒残差(五元)冲突 = 最高警戒（可能是针对你的蜜罐）。
```

> 注：抗体 #11 在 Phase A 的具象 = "编排的可验证结果是一条消息真的流过去了，不是又写了一份接口规范"。

---

## 6. 红线清单（Claude Code 不得做）

```
✗ 不得颠倒阶段顺序（Phase A 未过不得进 Phase B / 不得碰市场数据）
✗ 不得把多个 agent 的职责塞进一个重型调用（违背群组编排本质）
✗ 不得写死 agent 槽位的模型（必须保持可替换）
✗ 不得在 A0 未过前编写新的治理规范/schema 文档（仓库规范已足够）
✗ 不得写任何自动下单 / 自动调仓代码
✗ 不得绕过 human_igniter 的最终裁决
✗ 不得让原始数据洪流直接作为 main_agent 决策输入（必须先压缩）
✗ 不得把第六元素（人类嗅觉）写成自动判断逻辑
✗ 不得脱离 META_MODE 默认（实盘数据仅 B5 且仍不下单）
✗ 不得读取或硬编码任何密钥 / 券商凭证
```

---

## 7. 给 Claude Code 的启动提示词（Phase A · 可直接粘贴）

```
我有一个已存在的仓库 lingguan-zerogate。它是一套【多智能体（群组 Agent）
编排架构】的治理/记忆/规范外壳：已定义 6 个 agent 角色（human_igniter,
main_agent, datatidescout, game_theory_reviewer, trae_solo_script_governor,
external_memory_substrate）、完整 JSON schema、事件流（memory_system/
events|registry|runtime）、边界规则，以及 agent_model_routing.json /
model_interfaces.json 的模型路由框架。

但它目前【只有规范和模板，没有可运行的编排运行时】。唯一的 .py 只做事件回放校验。

请严格遵守仓库根目录的 CLAUDE.md（世界模型）和 USER.md（操作者契约）。

本阶段是 Phase A：编排运行时补完。
你的任务【不是消费市场数据、不是计算任何指标】。
你的任务是把已有的 6 个角色、schema、事件流、边界、模型路由，
接成一个【可端到端运行的多智能体编排骨架】。

后续我会为不同 agent 槽位接入不同的智力模型，所以每个槽位必须保持
模型无关、可替换，不得写死。

== 首个交付物 A0：可运行的编排骨架 ==
- 把 6 个 agent 角色实例化为可运行 stub（先放接口和占位逻辑，不放真实智力）
- 用现有 schema 定义它们之间的消息契约
- 让一条【模板消息】能端到端真实流过：
  human_igniter 点火 → datatidescout 产 template 快照
  → main_agent 产 template 四元/registration
  → game_theory_reviewer 产 template 审查
  → external_memory_substrate 写入事件流 → 回到 human_igniter 待裁决
- 全程 META_MODE，trade_lock=false，no_live_data
- 每个 agent 槽位通过 agent_model_routing 留出"未来插入不同模型"的接口

== A0 通过判据 ==
- 一条 template 消息真实地、可审计地、可回放地流过全部 6 个角色（跑着代码）
- 边界守卫生效：任何越权 / 自动下单 / 绕过 human_igniter 的尝试被拒绝
- 每个 agent 槽位的模型可替换，未写死

== 红线 ==
- 不消费真实市场数据（那是 Phase B，A0 通过后才进入）
- 不写自动下单 / 不绕过 human_igniter / 不读密钥
- 【A0 的交付物是"能跑起来的骨架"，不是更多 schema 或规范文档】——
  仓库已有足够规范，本阶段只补"端到端能跑通"这一件事
- 不把多个 agent 的职责塞进一个重型调用；每个 agent 是独立轻任务

== 动手前先做两件事，等我确认 ==
1. 复述你对"编排运行时补完"与"数据消费验真"区别的理解
2. 给出 A0 最小可运行骨架的构建计划，按 agent 角色分解，不要一次全建
```

---

## 8. 验真判据（两阶段）

```
Phase A 成功 = 一条 template 消息跑着代码端到端流过 6 个角色，边界守卫生效，模型槽可替换
            → 群组编排骨架真源激活 → 进 Phase B

Phase B 成功 = B0 在真实数据上、分布式流过架构、算出人类可解读可审计的残差
            → 四元+五元+六元体系真源激活 → 进 B1–B5

任一阶段失败 = 不是工程失败，是认知收获
            → 定位哪一环是装饰，记入失败抗体库

两阶段都禁止的结果：
   × 产出更多优美但不可运行/不可计算的规范文档
   × 用形式化外壳掩盖"还没跑过"这件事
```

---

## 附：迁移期间人类（你）唯一不可转移的动作

```
1. 选择 B0 的标的和日期（这是嗅觉，代码不替你选）
2. 复核 B0 残差是否对应真实异常（这是判断，代码不替你下结论）
3. 决定残差是否进入抗体库（这是裁决，代码只提交，不晋升）
4. 在 B5 之后，决定下单或不下单（这是主权，永不转移）
```

> 笔在你手上。代码是你的器械、衰减计时器、残差显微镜，以及——现在多了一个——
> 群组 agent 的编排骨架。但它始终是器械，不是替身。
