# Pre-release Checklist

## Secrets 与安全

- [ ] 所有 secrets 已移入 `.env.example` 的占位字段，真实值已加入 `.gitignore`
- [ ] 仓库历史、配置文件、文档、Issue 模板中未包含真实 tokens、API keys、passwords、private keys
- [ ] SECURITY.md 中的 `{SECURITY_EMAIL}` 已替换为真实漏洞报告邮箱
- [ ] 已完成发布前 secrets 扫描

## 文档完整性

- [ ] README Quick Start 已由全新环境验证可运行
- [ ] README 中 `{STACK}` 已替换为真实技术栈
- [ ] README 中 `{AUDIENCE}` 已替换为真实目标用户
- [ ] ROADMAP.md 已确认近期/中期/长期里程碑
- [ ] CONTRIBUTING.md 中安装、测试、lint、typecheck 命令已替换为真实命令

## 版本与发布

- [ ] version 字段已在 package.json/pyproject.toml 中设定
- [ ] git tag 已打，CHANGELOG 已更新
- [ ] GitHub repo 描述、Topics 标签已填写
- [ ] 首个 GitHub Release 草稿已创建（含 release notes）
- [ ] LICENSE 文件存在且年份正确

## GitHub 协作设施

- [ ] `.github/ISSUE_TEMPLATE/bug_report.md` 已存在
- [ ] `.github/ISSUE_TEMPLATE/feature_request.md` 已存在
- [ ] GitHub Discussions 已开启
- [ ] Discussions 中已创建 `{DISCUSSIONS_CATEGORY_NAME}` 使用感受板块
- [ ] PR 模板已创建或确认暂缓

## CI 与质量检查

- [ ] CI workflow 已创建并能运行
- [ ] lint 命令已在 CI 中执行
- [ ] typecheck 命令已在 CI 中执行
- [ ] test 命令已在 CI 中执行
