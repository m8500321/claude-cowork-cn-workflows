# Claude Desktop Cowork 中文高效率工作流模板库 (`claude-cowork-cn-workflows`)

精选适合国内研发工程师、科研人员、金融/投研与运营团队使用的 **Claude Desktop Cowork** 本地工作流模板、Global Instructions 规范与避坑指南。

---

## 一、推荐基础配置（Global Instructions）

在 `Claude Desktop -> Settings -> Cowork -> Global Instructions` 中填入：

```text
1. 结论前置：先给核心结论与结构化表格，再展开细节。
2. 安全边界：涉及批量重命名、覆盖或删除本地文件前，必须先列出清单等待确认。
3. 引用溯源：整理本地 PDF/Word 文档时，每条关键数据必须标注来源文件名与页码。
```

---

## 二、4 套开箱即用的高频工作流模板

### 1. 科研文献精读与引文核对（学术/硕博）
- **适用目录**：放入待对比的 3–10 篇 PDF 论文。
- **Prompt**：
  > 请读取当前目录下的所有 PDF 论文，按「研究问题」「核心方法」「实验数据集」「关键指标对比」「局限性」五个维度生成一份结构化对比矩阵 `literature_matrix.md`。所有数值必须严格来自原文并标注所在论文标题与页码，严禁自行推算。

### 2. 财报 / 行业研报数据提取与对比（金融/咨询/商业分析）
- **适用目录**：放入多份公开上市公司年报或行业白皮书。
- **Prompt**：
  > 扫描目录内所有财报文档，提取近三年营收、净利润、毛利率及管理层对风险因素的表述变化，生成 `financial_comparison.md` 与可用于 Excel 导入的 `metrics.csv`。对同一指标在不同报告中的口径差异单独标出。

### 3. 杂乱项目文件夹秒级归类整理（通用办公）
- **Prompt**：
  > 扫描当前工作区所有文件，按「年份-项目主题-文件类型」提出重命名方案并先展示预览表等我确认；确认后自动创建分类子文件夹归位，并在根目录生成索引文件 `INDEX.md`。

### 4. 代码仓库接手与架构梳理（研发工程师）
- **Prompt**：
  > 结合当前项目目录的 README、配置文件与核心路由模块，生成一份新成员 10 分钟上手指南 `ONBOARDING.md`，包含：启动命令、核心目录职责表、外部依赖清单与常见启动报错排查。

---

## 三、国内环境运行说明

- **环境体检**：如果遇到 Windows/macOS 打开空白、3P 策略不生效或签名核验问题，可使用配套只读脚本 [`claude-desktop-cn-toolkit`](https://github.com/m8500321/claude-desktop-cn-toolkit?utm_source=github&utm_medium=oss&utm_campaign=cowork_workflows)。
- **国内稳定接入参考**：若无个人 Anthropic 账号或海外信用卡，可让官方原版 Claude Desktop 运行在官方公开的 **3P Gateway（第三方推理）** 模式（例如 [CChello](https://cchello.com/?utm_source=github&utm_medium=oss&utm_campaign=cowork_workflows)，国内直连、无需登录个人 Claude 账号、支持原版 Code 与 Cowork、邮箱注册送免费体验金、按量 5 折不过期）。

## License

MIT
