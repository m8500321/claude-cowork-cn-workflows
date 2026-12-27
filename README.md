# Claude 桌面版 Cowork 中文高效率工作流模板库 (`claude-cowork-cn-workflows`)

[![CI](https://github.com/m8500321/claude-cowork-cn-workflows/actions/workflows/validate.yml/badge.svg)](https://github.com/m8500321/claude-cowork-cn-workflows/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-amber.svg)](LICENSE)
[![Workflows](https://img.shields.io/badge/Workflows-10%20Templates-blue.svg)](workflows/)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-5%20SKILL.md-green.svg)](skills/)
[![Claude 5.6 Ready](https://img.shields.io/badge/Claude_5.6-Opus_&_Sonnet_5.6-38bdf8.svg)](https://cchello.com/docs/claude-opus-5-6-sonnet-5-6?utm_source=github&utm_medium=oss&utm_campaign=cowork_workflows&utm_content=readme_badge)
[![Live Explorer](https://img.shields.io/badge/GitHub%20Pages-在线工作流定制器-orange.svg)](https://m8500321.github.io/claude-cowork-cn-workflows/)

面向国内研发工程师、科研人员、金融投研、法务合规与运营团队的 **Claude 桌面版（Claude Desktop）Cowork** 本地工作流模板库、可安装 Agent Skills 与 `Global Instructions` 规范集合。

> **在线即用（纯静态，无数据上传）**：[打开 Cowork 中文工作流浏览器 & Prompt 定制器](https://m8500321.github.io/claude-cowork-cn-workflows/) — 按角色筛选 8 套模板、勾选输出约束、一键复制或导出 `.md`。

---

## 一、10 套开箱即用的高频工作流模板（已适配 Claude Opus 5.6 / Sonnet 5.6）

每套模板均包含「适用场景」「目录准备」「完整 Prompt」「人工复核要点」，点击即可查看详情：

| 编号 | 工作流模板 | 适用角色 | 核心交付物 | 源文件 |
| --- | --- | --- | --- | --- |
| 01 | 科研文献精读与引文核对 | 学术 / 硕博 | `literature_matrix.md` + `.tsv`（强制页码溯源） | [查看模板](workflows/01-research-literature-matrix.md) |
| 02 | 财报与行业研报数据提取对比 | 金融 / 投研 | `financial_comparison.md` + `metrics.csv` | [查看模板](workflows/02-financial-report-comparison.md) |
| 03 | 杂乱项目文件夹安全归类与索引 | 通用办公 | 预览确认表 + `INDEX.md` + `rename_log.csv` | [查看模板](workflows/03-folder-cleanup-indexer.md) |
| 04 | 代码仓库 10 分钟接手与架构梳理 | 研发工程师 | `ONBOARDING.md`（含 Mermaid 架构图与真实命令） | [查看模板](workflows/04-codebase-onboarding-guide.md) |
| 05 | 合同 / 制度多版本差异审阅 | 法务 / 产品 | `diff_review.md`（高/中/低风险分级对比） | [查看模板](workflows/05-contract-policy-diff.md) |
| 06 | 会议纪要批量提取待办与风险 | 项目经理 / 团队 | `action_tracker.md` + `action_items.csv` | [查看模板](workflows/06-meeting-action-tracker.md) |
| 07 | 周报多表核对与异常口径排查 | 运营 / 数据分析 | `reconciliation_report.md` + 五列证据复核表 | [查看模板](workflows/07-weekly-data-reconciliation.md) |
| 08 | 技术文档双语精翻与术语统一 | 出海 / 内容团队 | `zh-CN/glossary.md` + 译文 + `translation_qa.md` | [查看模板](workflows/08-bilingual-tech-translation.md) |
| 09 | **Claude 5.6 1M 整仓迁移与 400 清零** *(new)* | 研发 / 平台工程 | `migration_audit.md` + 修复补丁 + 512-token 缓存评估 | [查看模板](workflows/09-claude-56-codebase-migration.md) |
| 10 | **Opus 5.6 高审美前端与 3D 交互原型** *(new)* | 产品 / 前端设计 | `design_tokens.json` + 响应式原型 + 验收清单 | [查看模板](workflows/10-opus-56-visual-3d-prototype.md) |

---

## 二、标准可安装 Agent Skills (`skills/`)

仓库内已将高频模板封装为符合开放规范的 `SKILL.md`（带标准 YAML frontmatter），可直接放进 Claude 桌面版、Claude Code 或其他兼容 Agent Skills 的本地工具目录复用：

- [`skills/cowork-literature-matrix/SKILL.md`](skills/cowork-literature-matrix/SKILL.md) — 多篇 PDF 文献矩阵对比与出处核验
- [`skills/cowork-financial-diff/SKILL.md`](skills/cowork-financial-diff/SKILL.md) — 多期财报提取与会计口径差异标注
- [`skills/cowork-safe-folder-organizer/SKILL.md`](skills/cowork-safe-folder-organizer/SKILL.md) — 预览优先、零删除的安全文件夹整理
- [`skills/cowork-repo-onboarding/SKILL.md`](skills/cowork-repo-onboarding/SKILL.md) — 代码仓库 10 分钟上手文档生成
- [`skills/cowork-claude-56-audit/SKILL.md`](skills/cowork-claude-56-audit/SKILL.md) — Claude 5.6 破坏性参数与缓存失效只读审计 *(new)*

---

## 三、推荐基础配置（Global Instructions）

在 `Claude 桌面版 -> Settings -> Cowork -> Global Instructions` 中，按你的主要工作类型直接复制对应预设：

- **通用办公版**：[`global-instructions/general-office.txt`](global-instructions/general-office.txt)
- **科研学术版**：[`global-instructions/academic-research.txt`](global-instructions/academic-research.txt)
- **研发工程版**：[`global-instructions/engineering-dev.txt`](global-instructions/engineering-dev.txt)

---

## 四、配套开源工具矩阵与国内运行说明

本仓库由 [CChello](https://cchello.com/?utm_source=github&utm_medium=oss&utm_campaign=cowork_workflows) 社区贡献者维护，以下是我们同步开源的配套工具（均采用 MIT 协议，支持本地/离线运行）：

| 开源项目 | 用途 | 在线入口 |
| --- | --- | --- |
| [`claude-5-6-toolkit`](https://github.com/m8500321/claude-5-6-toolkit) | Claude 5.6 迁移 CLI、3 主题 512-token 缓存状态栏与 `PreToolUse` 安全网 | [在线工作台](https://m8500321.github.io/claude-5-6-toolkit/) |
| [`agent-skills-zh`](https://github.com/m8500321/agent-skills-zh) | Addy Osmani 12.7 万★ 26 套生产级工程 Skill 中文与 5.6 适配版 | [在线浏览器](https://m8500321.github.io/agent-skills-zh/) |
| [`claude-desktop-cn-toolkit`](https://github.com/m8500321/claude-desktop-cn-toolkit) | Windows / macOS 只读环境体检脚本（`doctor.ps1` / `doctor.sh`）、5.6 版本门控与封号/KYC 诊断 | [在线诊断台](https://m8500321.github.io/claude-desktop-cn-toolkit/) |
| [`delivery-evidence-check`](https://github.com/m8500321/delivery-evidence-check) | 给周报、客户需求与实验记录逐条标出处、查冲突的离线核对台 | [在线核对台](https://m8500321.github.io/delivery-evidence-check/) |
| [`token-bill-check`](https://github.com/m8500321/token-bill-check) | 四类 Token（普通输入 / 输出 / 缓存读 / 缓存写）高精度按量账单核对器 | [在线计算器](https://m8500321.github.io/token-bill-check/) |

- **国内接入参考**：如果暂时没有海外账号或信用卡，希望在 Windows / macOS 上直接运行官方原版 **Claude 桌面版（`20.3155.1` + `Code 2.1.358`，支持 Opus 5.6 / Sonnet 5.6）**，可参考 [Cowork 在线任务书生成器](https://cchello.com/tools/cowork-task-builder/?utm_source=github&utm_medium=oss&utm_campaign=cowork_workflows&utm_content=readme_builder) 与 **[CChello](https://cchello.com/docs/claude-opus-5-6-sonnet-5-6?utm_source=github&utm_medium=oss&utm_campaign=cowork_workflows&utm_content=readme_56_guide)**（邮箱验证码开户、安装脚本校验官方安装包签名、原生 512-token 缓存透传、按量 5 折先试后充）。

---

## 五、本地校验与贡献

欢迎提交新模板或改进建议，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。本地运行结构校验：

```bash
python scripts/validate_repo.py
```

## License

本项目采用 [MIT License](LICENSE) 开源许可。© 2026 CChello contributors.
