# LingGuan ZeroGate

<p align="center">
  <img src="{LOGO_URL_OR_LOCAL_PATH}" alt="LingGuan ZeroGate Logo" width="160" />
</p>

<p align="center">
  <a href="{GITHUB_ACTIONS_URL}"><img src="https://img.shields.io/badge/ci-pending-lightgrey" alt="CI Status" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License" /></a>
  <a href="{RELEASE_URL}"><img src="https://img.shields.io/badge/release-v0.1.0-green" alt="Release" /></a>
  <a href="SECURITY.md"><img src="https://img.shields.io/badge/security-policy-important" alt="Security Policy" /></a>
  <a href="{DISCUSSIONS_URL}"><img src="https://img.shields.io/badge/feedback-discussions-purple" alt="GitHub Discussions" /></a>
</p>

面向高风险 AI 协作的归零式边界守门系统。

## 项目状态

```text
项目名称：LingGuan ZeroGate
核心功能：面向高风险 AI 协作的归零式边界守门系统
当前状态：内部可用，准备首次公开发布
技术栈：{STACK}
目标用户：{AUDIENCE}
首发版本：v0.1.0
```

## Highlights

- 归零式边界守门：当上下文不足、风险过高、授权不清或证据不足时，系统优先归零。
- 人类主权优先：关键判断、授权、发布、执行、升级均保留人类最终裁决权。
- 高风险协作防漂移：通过边界、状态、记忆、反馈、复盘机制降低 Agent 越权概率。
- 可审计协作链路：关键判断、边界触发、失败案例、用户反馈可沉淀为可追踪记录。
- 反馈驱动演进：用户可通过 Discussions、Issue、fork 后使用日志等方式回传使用感受。

## Quick Start

```bash
git clone {REPOSITORY_URL}
cd {REPOSITORY_NAME}
{SETUP_COMMAND}
```

配置环境变量：

```bash
cp .env.example .env
```

运行检查：

```bash
{LINT_COMMAND}
{TEST_COMMAND}
{TYPECHECK_COMMAND}
```

## 架构说明

```text
人类目标 / 高风险协作场景
        ↓
归零式边界守门层
        ↓
上下文检查 / 授权检查 / 风险检查 / 证据检查
        ↓
允许继续：进入受控协作路径
不允许继续：归零 / 后撤 / 请求人类裁决
        ↓
使用记录 / 反馈 / 复盘 / 版本演进
```

## 反馈 & 使用记录

LingGuan ZeroGate 将用户反馈视为产品演进的一部分。欢迎用户在真实使用后回传体验、误判案例、边界触发场景和改进建议。

### GitHub Discussions 使用感受板块

请在 GitHub Discussions 中使用 `{DISCUSSIONS_CATEGORY_NAME}` 板块提交使用感受。推荐标题格式：

```text
[Usage Feedback] {场景名称} - {一句话总结}
```

### Issue 模板中的使用场景描述字段

Bug Report 和 Feature Request 模板均包含“使用场景描述”字段。请尽量说明使用场景、输入目标、风险边界、期望行为和实际表现。

### feedback.md 轻量模板

用户可以 fork 项目后创建 `feedback.md`：

```markdown
# feedback.md

## 使用日期

{YYYY-MM-DD}

## 使用场景描述

{描述你在什么场景下使用 LingGuan ZeroGate}

## 遇到的问题

{描述实际遇到的问题、误判、缺失、困惑或边界不清的位置}

## 建议的改进

{描述你希望项目如何改进}

## 是否适合进入 CHANGELOG user-feedback 条目

- [ ] 是
- [ ] 否
- [ ] 需要 maintainer 判断
```

Maintainer 可定期将高价值反馈整理进 CHANGELOG 的 `user-feedback` 条目中。

## License

MIT License. See LICENSE.
