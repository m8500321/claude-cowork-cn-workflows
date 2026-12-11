# 贡献指南 · Contributing

欢迎提交新的 **Claude 桌面版 Cowork** 中文工作流模板、Agent Skill 或实测避坑经验！

## 新增工作流模板规范

1. 在 `workflows/` 下按编号新增 Markdown 文件（例如 `09-your-workflow.md`）。
2. 文件需包含以下章节：
   - `## 适用场景`
   - `## 完整 Prompt（直接复制到 Cowork）`
   - `## 人工复核要点`
3. 示例数据必须是公开或脱敏合成数据，**切勿包含任何真实客户隐私、密钥、Token 或真实账号密码**。
4. 提交 PR 前可运行 `python scripts/validate_repo.py` 校验结构完整性。

## 新增 Agent Skill 规范

1. 在 `skills/<skill-name>/SKILL.md` 下创建标准 Skill 文件。
2. 顶部必须包含标准 YAML frontmatter（`name` 与 `description`）。
3. 明确写出安全边界（例如破坏性文件操作前先出预览表、禁止编造未出现的数据与引文）。

## 许可说明

向本仓库提交贡献即表示你同意你的贡献按仓库根目录的 [MIT License](LICENSE) 开源发布。
