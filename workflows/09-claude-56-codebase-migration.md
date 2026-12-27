# 工作流 09：Claude Opus 5.6 / Sonnet 5.6 1M 长上下文整仓迁移与 400 报错清零

## 适用场景

将存量项目中的 Anthropic / Claude SDK 调用、MCP 配置文件与 Agent 提示词从 4.x / 5.5 平滑升级至 **Claude Opus 5.6 (`claude-opus-5-6`)** 与 **Claude Sonnet 5.6 (`claude-sonnet-5-6`)**，一次消除 `HTTP 400` / `HTTP 403` 与缓存失效陷阱。

## 目录准备

- `01_Input/`：待审计的源码目录、配置文件与现网错误日志（只读）
- `02_Deliverables/`：输出的 `migration_audit.md`、`fixed_payloads/` 与 `regression_checklist.md`

## 完整 Prompt

```markdown
你现在是一名资深 AI 平台兼容工程师，请只读扫描 `01_Input/` 中的全部代码与 JSON 配置，针对 2026 年 12 月发布的 Claude Opus 5.6 / Sonnet 5.6 破坏性变更，在 `02_Deliverables/` 输出完整迁移报告与修复补丁：

1. 强制检查以下 7 类兼容红线并逐条标注文件路径与行号：
   - `thinking: {"type": "enabled", "budget_tokens": ...}` -> 必须改写为 `thinking: {"type": "adaptive"}` + `output_config.effort`
   - `thinking: {"type": "disabled"}` -> 移除 `thinking` 并改用 `output_config: {"effort": "low"}`
   - 废弃字段 `between_tools`
   - 冲突采样参数 `temperature` / `top_p` / `top_k`
   - 严格工具 Schema 中的 `"nullable": true` -> 改为标准联合类型 `["string", "null"]`
   - 同一会话动态修改 `output_config.effort` 导致 512-token Prompt Caching 整体失效
   - Claude Code CLI 版本低于 `2.1.354`（会触发 HTTP 403）
2. 禁止删除或破坏旧版模型（5.5 / 5.2）向后兼容分支。
3. 输出 `02_Deliverables/migration_audit.md`（含风险分级、修改前后 diff、以及 512-token 95% 缓存读折扣的月度成本估算）。
```

## 人工复核要点

- 确认所有生产调用在单会话内锁定同一 `output_config.effort` 档位；
- 优先在沙箱或隔离账号用真实请求验证 `cache_read_input_tokens > 0` 与整数账单无误后再切流。
