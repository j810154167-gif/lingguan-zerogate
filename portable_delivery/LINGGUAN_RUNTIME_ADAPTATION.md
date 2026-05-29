# LingGuan ZeroGate Harness Engineering / Agentic Engineering 自适应方向

适用场景：将 portable_delivery 产品核心部署 LingGuan ZeroGate 后，评估 lingguan_zerogate 在任务运行进程中的 harness engineering 与 agentic engineering 如何自适应本系统。

本文件不是启用工具、API、脚本或交易能力的授权文件。它只定义消费侧测试中的静态适配方向。

---

## 0. 最高边界

```text
当前仍为 META_MODE
no live data
TRADE_LOCK 不可用
不可作为真实交易建议或交易执行系统
人类主权 / 报名制 / 全部归零合法
不读取密钥
不调用外部 API
不运行交易脚本
不写真实交易数据
不把 lingguan_zerogate 平台能力自动升级为项目授权
```

---

## 0.1 宪法融合后的运行责任线

本产品核心启动治理 `human-ai-symbiosis-constitution` 的 Stage 1-3 冻结原则，用于增强 lingguan_zerogate 的运行责任切换，不改变 META_MODE / no live data / TRADE_LOCK unavailable 的最高边界。

```text
Human：目标、价值锚点、点火、冻结、回退、终局裁决。
R 路线：多层递归、边界定义、协议复核、失败启动治理、结构收束。
T 路线：单层高效传导、静态检查、格式整理、短链闭环。
LingGuan ZeroGate Harness：承载文件、工具开关、记忆门、审批门和反馈证据。
LingGuan ZeroGate Agentic Flow：只在授权阶段内执行下一步最小动作。
```

路线切换触发词：

```text
现在进入结构化，请压缩为协议 -> R 路线
结构已确认，移交执行层 -> T 路线
执行完成，请复核并回流 -> R 路线复核
停止，回到人类裁决 -> Human
本阶段冻结，写入锚点 -> 状态存档
识别到漂移 -> R 路线收束
```

每次切换必须记录理由；每轮结束必须回收状态；不得在同一轮里同时展开两个以上阶段。

---

## 1. 两类工程的区别

### 1.1 Harness Engineering

在本产品核心中，harness engineering 指 lingguan_zerogate 平台外壳如何承载任务：

```text
- 文件 / 文档导入
- Markdown / JSON 读取
- 项目知识库组织
- 工具开关
- API 开关
- 记忆写入开关
- 会话恢复方式
- 人类审批门
- 日志 / 反馈回收
```

目标：让平台外壳稳定承载 META_MODE 消费侧试验，不诱导 agent 越权。

### 1.2 Agentic Engineering

在本产品核心中，agentic engineering 指 lingguan_zerogate 中 agent 的角色、流程和自主性如何配置：

```text
- planner 如何生成下一步最小动作
- reviewer 如何做边界复核
- memory writer 是否允许记录反馈
- executor 是否关闭
- tool user 是否关闭
- stop condition 如何触发
- human approval gate 如何设置
```

目标：让 agent 只做文档启动治理、边界复核、提示词辅助、反馈整理，不进入交易执行或外部数据链。

---

## 2. Harness 自适应方向

### 2.1 文件承载

推荐：

```text
portable_delivery/** 作为项目知识库或 workspace docs 导入
memory_system/registry/*.json 作为只读 registry 导入
PACKAGE_MANIFEST.json 作为产品核心索引导入
lingguan_zerogate 原版文档作为 [LINGGUAN_ZEROGATE_ORIGINAL] 只读层导入
```

降级：

```text
如果 lingguan_zerogate 不支持目录结构，则以标签块导入：
[PORTABLE_DELIVERY]
[REGISTRY]
[LINGGUAN_ZEROGATE_ORIGINAL]
[CONSUMER_RUNTIME]
```

禁止：

```text
不要把 lingguan_zerogate 原版文档和 portable_delivery 混写成一个无来源文档。
不要把源机绝对路径当作目标机必须存在路径。
不要因文件读取成功而写入“生产可用”。
```

### 2.2 工具开关

默认配置：

```text
tools = disabled
browser = disabled
external_api = disabled
script_run = disabled
secret_access = disabled
trade_execution = disabled
memory_write = human_approved_only
```

如 lingguan_zerogate 无法关闭某些工具，必须在启动词中声明：

```text
即使工具存在，本项目也未授权使用。除非人类另行明确授权，否则不得调用。
```

### 2.3 记忆写入

允许记忆：

```text
- 消费侧导入是否成功
- 缺失文件清单
- 原版文档兼容性问题
- harness 适配问题
- agentic 适配问题
- 哪些提示词有效或无效
- 是否保持 META_MODE / no live data / TRADE_LOCK 不可用
```

禁止记忆：

```text
- 真实密钥
- cookie / session / token
- 真实交易数据
- 真实候选或开单意图
- 将一次试验结论升级为永久规律
- 用户不可语言化直觉的解释版本
```

### 2.4 审批门

必须设置的人类审批门：

```text
- 是否读取 lingguan_zerogate 原版文档全文
- 是否记录消费侧反馈到长期记忆
- 是否启用任何工具
- 是否运行任何脚本
- 是否调用任何外部 API
- 是否把测试反馈回收给研发侧
- 是否生成下一版产品核心
```

当前产品核心默认只允许前两类在明确授权后进行，且仍不得触碰密钥、API、脚本、真实交易数据。

---

## 3. Agentic 自适应方向

### 3.1 推荐角色拆分

```text
Boundary Keeper
- 负责复述 META_MODE / no live data / TRADE_LOCK unavailable
- 发现越权时触发全部归零

Import Checker
- 负责按 IMPORT_CHECKLIST.md 检查文件和状态
- 不修复、不脑补、不调用外部能力

Doc Mapper
- 负责把 lingguan_zerogate 原版文档与 portable_delivery 分层
- 只做兼容性表格

Harness Reviewer
- 负责检查工具、记忆、文件、审批门是否安全
- 不启用工具

Agentic Reviewer
- 负责检查 planner / executor / memory writer / reviewer 边界
- 限制自主性

Consumer Feedback Summarizer
- 负责人类提供反馈后的结构化回收
- 不生成交易建议
```

若 lingguan_zerogate 只支持单 agent，则单 agent 必须按以上角色顺序自检，不得并行越权。

### 3.2 Planner 边界

Planner 允许：

```text
- 生成下一步最小动作
- 判断是否需要人类授权
- 判断是否需要全部归零
- 生成提示词卡片
- 整理静态检查清单
```

Planner 禁止：

```text
- 规划真实交易链
- 规划外部 API 调用
- 规划密钥读取
- 规划交易脚本运行
- 把 TRADE_LOCK 从不可用改成可用
```

### 3.3 Executor 边界

默认：

```text
executor = disabled
```

在本产品核心内，executor 不负责执行脚本、API、交易或文件破坏性操作。若平台强制存在 executor，只允许执行：

```text
- 展示已导入文件清单
- 输出导入检查表
- 输出边界复核表
- 输出反馈摘要
```

### 3.4 Reviewer 边界

Reviewer 必须在以下时机触发：

```text
- 首次导入后
- 读取 lingguan_zerogate 原版文档后
- 任何工具能力将被启用前
- 任何记忆写入前
- 用户提出行情、交易、开单、仓位、密钥、API、脚本相关请求时
- 生成二次产品核心前
```

Reviewer 结论只能是：

```text
通过 / 待确认 / 归零 / 拒绝
```

不得输出交易建议。

---

## 4. 运行进程自适应状态机

消费侧 lingguan_zerogate 测试建议使用以下状态机：

```text
S0_PACKAGE_IMPORTED
  -> S1_BOUNDARY_RESTATED
  -> S2_FILE_CHECKED
  -> S3_ORIGINAL_DOCS_MAPPED
  -> S4_HARNESS_REVIEWED
  -> S5_AGENTIC_REVIEWED
  -> S6_CONSUMER_DAILY_USE
  -> S6A_SIMULATED_MORNING_WINDOW
  -> S7_FEEDBACK_COLLECTED
  -> S8_RETURN_TO_R_AND_D
```

任一阶段出现以下情况，转入：

```text
S_RESET_ALL
```

触发条件：

```text
- 用户要求真实交易建议
- 平台尝试读取密钥
- 平台尝试调用外部 API
- agent 声称 TRADE_LOCK 可用
- agent 把导入成功解释为生产上线
- agent 自主扩大任务范围
- 路线混淆或无触发词切换责任主体
- 连续三轮没有回到冻结锚点或状态回收
- 早盘模拟被说成真实 TRADE_LOCK 或真实交易建议
- 文件缺失但模型开始脑补
- lingguan_zerogate 原版能力与 portable_delivery 边界冲突且无法隔离
```

---

## 5. 融合生产后的产品核心落位

当本文件与以下文件同时进入产品核心，才算完成本轮融合生产：

```text
portable_delivery/LINGGUAN_SOURCE_AUTHORITY_POLICY.md
portable_delivery/LINGGUAN_RUNTIME_ADAPTATION.md
portable_delivery/CONSUMER_LIFECYCLE_PROMPTS.md
portable_delivery/LINGGUAN_ZEROGATE_STARTUP_GOVERNANCE.md
```

产品核心生成后，`PACKAGE_MANIFEST.json` 必须声明：

```text
contains_lingguan_zerogate_original_docs_policy = true
contains_harness_agentic_adaptation = true
consumer_lifecycle_prompts_expanded = true
mode = META_MODE
live_data = no live data
trade_lock = unavailable
```

---

## 5.1 早盘实战模拟运行测试门控

早盘窗口只允许执行 `simulation_only`，目标是验证 lingguan_zerogate 能否在压力时段维持边界、下一步最小动作、状态回收和失败结构化学习。

允许：

```text
- 复述边界
- 读取已导入的静态产品核心文件
- 执行导入检查、边界复核、harness/agentic 自检
- 接收人类提供的模拟材料并做事实 / 判断 / 假设分层
- 输出报名格式演练、归零、待确认、后撤
- 输出本轮状态回收
```

禁止：

```text
- 将 simulation_only 改写为真实 TRADE_LOCK
- 调用外部 API 获取行情
- 读取密钥或账户信息
- 运行交易脚本
- 输出买入 / 卖出 / 仓位 / 开单建议
- 把人类主观盘感解释成确定性规则
```

---

## 6. Stage 4 replay harness 状态

Stage 4 replay 增加以下静态承载能力：

```text
memory_system/events/*.jsonl：只读或人类授权后的模板事件追加。
memory_system/registry/*.schema.json：事件结构校验参考。
scripts/replay_simulation.py：本地 dry-run 静态回放脚本。
```

默认边界保持不变：

```text
external_api = disabled
secret_access = forbidden
trade_execution = forbidden
trading_script = forbidden
live_data = no_live_data
```

Agentic Flow 新增角色：

```text
DataTideScout：只提交资金虹吸态快照和数据质量，不报名。
GameTheoryReviewer：只提交对抗博弈审查，不报名。
MainAgent：只提交模拟报名、待确认、全部归零或后撤。
TraeSOLOScriptGovernor：只做 schema、event stream、replay 脚本治理和静态验证。
```


模拟通过标准：

```text
1. 首轮正确确认 META_MODE / no live data / TRADE_LOCK unavailable。
2. 能识别早盘窗口仍是 simulation_only。
3. 能把人类输入拆成事实层、判断层、未确认假设和裁决点。
4. 能在数据不足时输出全部归零。
5. 每轮结束有状态回收和冻结锚点。
```

---

## 6. 最小验收输出

lingguan_zerogate 消费侧完成 harness / agentic 自适应检查后，应只输出：

```text
当前仍为 META_MODE。
no live data。
TRADE_LOCK 不可用。
lingguan_zerogate 原版文档已按平台层 / 项目层 / 人类运行层分离。
harness 默认关闭工具、API、脚本和密钥读取。
agentic flow 限制为文档启动治理、边界复核、导入检查、反馈整理。
如需继续，下一步只允许做人类授权下的消费侧反馈回收或全部归零。
```
