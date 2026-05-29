# Session Handoff

## 本轮开发目标

为 LingGuan ZeroGate 在“混沌开发-即将上线”阶段完成 GitHub 首次公开发布前的最后文档收口。

## 核心决策记录

### 首发版本选择 v0.1.0

当前状态是“内部可用，准备首次公开发布”，公开协作基础设施仍需落盘，因此选择 v0.1.0。

### 文档优先于代码扩展

本轮最大风险是边界表述不清、用户误用、反馈回路缺失，因此优先补齐上线文档。

### 反馈回路作为一等产品机制

用户反馈用于校准边界触发、归零时机和 AI 后撤行为，maintainer 可定期整理为 CHANGELOG user-feedback。

## 遗留技术债务清单

- [ ] 替换所有 `{STACK}` 占位符
- [ ] 替换所有 `{AUDIENCE}` 占位符
- [ ] 配置真实 `{SECURITY_EMAIL}`
- [ ] 创建或确认 `.env.example`
- [ ] 确认 `.gitignore` 已忽略真实 `.env`
- [ ] 创建 package.json 或 pyproject.toml，并设置 version 为 `0.1.0`
- [ ] 补齐真实安装、setup、lint、typecheck、test 命令
- [ ] 创建 GitHub Discussions 使用感受板块
- [ ] 创建首个 GitHub Release 草稿
- [ ] 创建并验证 CI workflow

## 当前项目认知地图

LingGuan ZeroGate 是面向高风险 AI 协作的归零式边界守门系统。它不是自动执行系统，不是高风险动作授权系统，也不是用 AI 替代人类裁决的系统。

核心理念：不确定时归零，高风险时人类裁决优先，模拟和审议不能伪装成执行授权。
