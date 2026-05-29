# Contributing

感谢你考虑为 LingGuan ZeroGate 做贡献。

## 开发环境搭建

```bash
git clone {REPOSITORY_URL}
cd {REPOSITORY_NAME}
{INSTALL_COMMAND}
cp .env.example .env
{LINT_COMMAND}
{TYPECHECK_COMMAND}
{TEST_COMMAND}
```

## PR 流程

1. 从默认分支创建新分支。
2. 完成最小范围修改。
3. 更新相关文档或模板。
4. 运行本地检查。
5. 提交 PR，并说明修改目的、范围、风险影响、是否影响边界守门逻辑、是否需要更新 CHANGELOG。

## Commit 规范

本项目使用 Conventional Commits。

```text
<type>(optional-scope): <description>
```

推荐类型：

```text
feat: 新能力或新模板
fix: 修复问题
docs: 文档修改
chore: 工程维护
refactor: 不改变外部行为的重构
test: 测试或验证补充
security: 安全修复或安全策略改进
```

## 安全与边界要求

贡献不得引入明文 secrets、未授权外部 API 调用、绕过人类授权的执行路径、将模拟包装成确定性指令的内容。
