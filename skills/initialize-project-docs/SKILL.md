---
name: initialize-project-docs
description: Initialize or reconcile a project documentation directory with docs, debug, concept, AI guidance, local-file ignore rules, and optional technology-specific experience files. Use when asked to set up the documentation structure itself; for numbering, baselines, and registers inside an established area, use standardize-project-docs.
---

# Initialize Project Docs

把空目录或已有文档目录整理成可发现、可继续维护的项目文档入口。先读目标目录及上级的 `AGENTS.md`、`CLAUDE.md`、`README.md`、`.gitignore` 和现有文档；以实际项目约定决定名称和归属，不照搬另一个项目的业务内容。

## 初始化判断

- 先确定目标确实是**项目文档根目录**，不是业务代码仓、故事子目录或经验库本身；目标不明确时先核对路径。
- 已有目录或入口承担相同职责时复用它，避免同时维护两套权威索引。保留现有文件和换行符，不覆盖旧内容。
- 查项目当前维护范围的构建清单、依赖声明、运行配置和权威文档，确认实际在用的技术栈及版本；不要只凭目录名或某个间接依赖推定。
- 技术栈名称、版本和模块归属写入项目基线；只有会改变该技术栈后续实现或排查判断的已验证经验，才放进 `ai/experience/<stack>.md`。跨技术栈约束留在通用规则或长期约束中，避免重复抄写。
- 缺少骨架时运行 `python3 <本 Skill 目录>/scripts/bootstrap.py --target <目标目录> [--name <展示名称>] [--with-change] [--stack <技术栈代号> ...]`。先加 `--dry-run` 看计划，再执行。`change/` 只在项目确有跨故事变更台账时启用；`--stack` 只传已确认且需要独立经验的技术栈，使用小写字母、数字和连字符（如 `java`、`vue`、`postgresql`）。
- 脚本只创建缺失文件，并在 `.gitignore` 缺少本地 AI 配置规则时追加 `/ai/local.md`。它不生成业务事实、作者信息或本机路径，也不修改现有 README、AI 入口和规则；已有入口或技术栈索引需要新增链接时，由 Agent 在核对后补充。

## 交付结构与职责

| 入口 | 职责 |
| --- | --- |
| `README.md` | 人类导航：指向各目录及当前有效项目入口 |
| `docs/` | 故事、需求、设计、测试与原始资料；具体分层沿用项目规则 |
| `debug/` | 可复用的排查结论；按主题归档，同题按时间追加，结论与证据分开 |
| `concept/` | 跨故事稳定口径；结论、适用范围和可核验依据放在同一处 |
| `ai/` | Agent 的阅读入口、已确认长期约束与已核实基线；`ai/local.md` 只存本机配置且不得入库 |
| `ai/experience/<stack>.md` | 可选：只记录该技术栈在本项目已核验的经验，写明适用模块、版本、证据和失效边界；多技术栈分别维护 |
| `AGENTS.md` | 没有现成 AI 入口时，引导 Agent 读取本仓规则；已有 `AGENTS.md` 或 `CLAUDE.md` 时人工核对并补链接 |
| `.gitignore` | 忽略 `ai/local.md`；其他规则按项目需要追加，不凭模板扩大忽略范围 |

脚本生成的空索引、基线和技术栈文件是待填入口，不表示已有结论。根据已核验的项目资料补充技术栈经验；已有经验散落在旧文档时逐条核实后整理，不直接复制旧口径。缺少证据时保留空白，不写通用建议冒充项目经验。初始化后核对 README、AI 入口和相对链接是否能找到新目录；项目已有文档检查器时运行它。需要编号、唯一登记处或归档状态规则时，再用 `standardize-project-docs`，不要把这套目录骨架当成业务文档模板。
