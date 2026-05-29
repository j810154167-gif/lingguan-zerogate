# Security Policy

## 漏洞报告邮箱

```text
{SECURITY_EMAIL}
```

请不要在公开 Issue、Discussion、Pull Request 或社交媒体中披露未修复漏洞细节。

## 响应 SLA

- 初次确认：{INITIAL_RESPONSE_SLA}
- 初步分级：{TRIAGE_SLA}
- 修复计划：{FIX_PLAN_SLA}
- 公开披露：在修复版本、缓解方案或维护者说明准备完成后进行

## 已知风险声明

LingGuan ZeroGate 当前处于 v0.1.0 首次公开发布阶段，仍可能存在以下风险：

- {STACK} 相关自动化测试和 CI 尚未完全固化
- {AUDIENCE} 的真实使用路径仍在收集反馈
- 部分文档、模板和边界规则仍处于早期稳定阶段
- package.json / pyproject.toml 等发布元数据可能尚未完全补齐
- 使用者可能误将“边界守门 / 模拟 / 审议”理解为“执行授权”

## 密钥处理原则

仓库不得提交 API keys、tokens、passwords、private keys、cookies、production secrets 或 personal access tokens。
