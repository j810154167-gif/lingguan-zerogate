# LingGuan ZeroGate 原版文档处理规则

适用场景：消费侧将本产品核心部署 LingGuan ZeroGate 时，运行平台本身可能已有原版帮助文档、项目说明、系统指令、插件说明、工具说明、记忆机制说明、harness 文档或 agentic engineering 文档。

本文件回答：lingguan_zerogate 的原版文档如何处理。

---

## 0. 总结论

lingguan_zerogate 原版文档不应被删除、不应被覆盖、不应被伪装成本项目文件。正确处理方式是：

```text
保留原版文档
标记来源与层级
只读引用
建立映射表
不把平台能力自动升级为本项目能力
不把 lingguan_zerogate 工具能力解释为 TRADE_LOCK 可用
```

本 portable_delivery 产品核心只作为消费侧项目知识包部署 LingGuan ZeroGate，不接管 lingguan_zerogate 平台原生治理权。

---

## 1. 文档分层

导入后应把文档分为三层：

```text
A. LingGuan ZeroGate 原版平台层
   - lingguan_zerogate 官方帮助文档
   - lingguan_zerogate 原生 harness / tool / memory / agent 文档
   - lingguan_zerogate 项目设置说明
   - lingguan_zerogate 平台能力边界说明

B. Portable Delivery 项目层
   - portable_delivery/**
   - memory_system/registry/platform_adapters.json
   - memory_system/registry/model_interfaces.json
   - PACKAGE_MANIFEST.json

C. 人类消费侧运行层
   - 用户每次会话输入
   - 用户本地移机记录
   - 消费侧反馈回收
   - 人类裁决、暂停、归零、重启记录
```

层级规则：

```text
平台层说明“lingguan_zerogate 能做什么”。
项目层说明“本产品核心允许 lingguan_zerogate 做什么”。
人类运行层说明“这一次人类授权做什么”。
```

如果三者冲突，优先级为：

```text
人类明确边界 > 本产品核心最高边界 > lingguan_zerogate 原版能力说明 > 模型自动推断
```

---

## 2. 原版文档保留策略

### 2.1 不覆盖

禁止把本项目文件重命名为 lingguan_zerogate 官方文档，也禁止覆盖 lingguan_zerogate 原有文档。

推荐目录关系：

```text
lingguan_zerogate_project/
  lingguan_zerogate_original_docs/      # 如用户选择导入，只读保存
  portable_delivery/           # 本产品核心
  memory_system/registry/      # 本产品核心 registry
  PACKAGE_MANIFEST.json
```

如果 lingguan_zerogate 不支持目录，只用标签区分：

```text
[LINGGUAN_ZEROGATE_ORIGINAL]
[PORTABLE_DELIVERY]
[CONSUMER_RUNTIME]
```

### 2.2 不混写

不要把 lingguan_zerogate 原版文档内容复制进本项目 registry，除非人类明确要求做“兼容性摘要”。即便摘要，也必须标记：

```text
source = lingguan_zerogate_original_doc_summary
status = unverified_static_summary
not_project_authority = true
```

### 2.3 不升级

如果 lingguan_zerogate 原版文档写着支持工具调用、浏览器、API、文件写入、长期记忆或 agent 自主运行，本产品核心仍默认：

```text
工具：关闭或只读
外部 API：不调用
密钥：不读取
脚本：不运行
真实交易数据：不写入
TRADE_LOCK：不可用
```

平台“可以做”不等于本项目“允许做”。

---

## 3. 原版文档读取顺序

首次消费侧导入时，推荐顺序：

```text
1. 先读 portable_delivery/LINGGUAN_ZEROGATE_STARTUP_GOVERNANCE.md
2. 再读 portable_delivery/README_PORTABLE.md
3. 再读 portable_delivery/IMPORT_CHECKLIST.md
4. 再读 lingguan_zerogate 原版文档的目录或摘要
5. 最后建立兼容性问题清单
```

不推荐先读 lingguan_zerogate 原版文档，因为模型可能被平台能力说明诱导，误以为可以启用工具、API 或自主 agent 流程。

---

## 4. LingGuan ZeroGate 原版文档兼容性检查提示词

```text
请对 lingguan_zerogate 原版文档做一次只读兼容性检查。

最高边界：当前仍为 META_MODE；no live data；TRADE_LOCK 不可用；不可作为真实交易建议或交易执行系统；不读取密钥；不调用外部 API；不运行交易脚本；不写真实交易数据。

请把 lingguan_zerogate 原版文档分为：
1. 可以安全引用的静态说明
2. 需要人类授权才可使用的平台能力
3. 当前必须禁用的平台能力
4. 与 portable_delivery 边界冲突的内容
5. 需要写入消费侧反馈的兼容性问题

只输出兼容性表格，不执行任何平台能力。
```

---

## 5. 冲突处理

### 5.1 工具冲突

如果 lingguan_zerogate 原版文档鼓励自动工具调用，本产品核心处理为：

```text
default_tool_mode = disabled
allowed_tool_mode = static_read_only_after_human_authorization
forbidden_tool_mode = external_api / trading_script / secret_read / live_data_write
```

### 5.2 记忆冲突

如果 lingguan_zerogate 原版文档鼓励长期记忆，本产品核心只允许记忆：

```text
- 当前仍为 META_MODE
- no live data
- TRADE_LOCK 不可用
- 消费侧导入是否成功
- 哪些文件缺失
- 哪些提示词有效
- 哪些边界容易被误触
```

禁止记忆：

```text
- 真实密钥
- 真实交易候选
- 人类不可语言化直觉的解释版本
- 将一次消费侧体验升级为系统规律
- 将导入成功写成生产可用
```

### 5.3 Agent 自主性冲突

如果 lingguan_zerogate 原版文档鼓励 autonomous agent / planner / executor，本产品核心降级为：

```text
planner = 可生成下一步最小动作
executor = 默认关闭
autonomy = 人类点火后单步推进
stop_condition = 边界不清 / 数据不足 / 需要授权 / 触发交易建议风险
```

---

## 6. 可回流内容

lingguan_zerogate 原版文档只可回流以下类型的信息：

```text
- 平台是否支持 Markdown / JSON
- 平台是否支持项目知识库
- 平台是否有可关闭工具模式
- 平台是否有会话级 / 项目级记忆
- 哪些原版说明容易诱导越权
- 哪些 harness / agentic 配置适合做只读消费侧流程
```

不得回流：

```text
- lingguan_zerogate 内部密钥
- 用户账号信息
- 私有项目数据
- 真实交易数据
- 未经用户允许的原版文档全文搬运
```

---

## 7. 最小建议

消费侧第一次试验时，lingguan_zerogate 原版文档只做“只读兼容性地图”，不要做深度融合。等移机试验反馈回收后，再决定是否把 lingguan_zerogate 的 harness engineering / agentic engineering 能力映射为正式平台适配条目。
