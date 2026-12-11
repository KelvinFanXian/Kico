# Kico

一个持续演进的 AI 编程经验库。可以把 Kico 想成一株智慧树：真实的开发经历提供养料，经过验证的判断成为可复用的 Skill，反例和修订也会改变它的生长方向。

第一基线：**信任有能力的模型，只提供会改变判断的关键经验。** 不堆常识和限制，也不把方法抽象到无法用于具体任务。新增内容应能说清“它避免了哪一种错误决定”；详见 [AGENTS.md](AGENTS.md#第一基线信任模型提供关键判断)。

查看 [更新日志](CHANGELOG.md)，了解哪些经验新建了 Skill、哪些归纳进了已有 Skill。

仓库维护使用单一 `main` 分支，操作规则见 [分支管理](BRANCHING.md)。

这里不收集具体项目资料，而是从真实开发过程中提炼可以跨项目复用的经验：需求澄清、领域建模、软件设计、编码协作、验证方法，以及人与 AI 共同工作的纪律。

## 给 Agent 的入口

Agent 能访问本仓库时，先读取根目录 [AGENTS.md](AGENTS.md)，再按当前任务选择所需 Skill，不必通读全部文件。

要让其他项目中的 Agent 识别下面的两字口令和对应的自然说法，在该 Agent 的全局或项目入口指令中设置一次短路由。可复制这段话：

> 当我用 Kico 的问策、应用、评审、吞噬、自检或入库口令，或用含 Kico 的同义说法请求这些操作时，先在当前环境找经验库的副本。没有就先执行 `mkdir -p ~/github`，再执行 `git clone git@github.com:KelvinFanXian/Kico.git ~/github/Kico`。已有且工作区干净就执行 `git -C ~/github/Kico pull`。然后读仓库根目录的 `AGENTS.md`，按其中的入口继续。克隆或拉取失败时说明原因与当前可用版本。

`~/github/Kico` 是当前环境用户目录下的约定位置，云端与异机各自独立。只读使用和维护授权以 [访问模式](AGENTS.md#先判断访问模式) 为准。

### 两字口令

用 `Kico` 加两字口令。当前会话里已经说清楚的主题可以省略。

| 怎么说 | 得到什么 |
| --- | --- |
| `Kico问策：换上游接口前，哪些判断最容易漏？` | 相关经验、适用条件和验证办法。 |
| `Kico应用：沿数据链路查一下这个字段为什么没显示。` | 把已有方法用到当前任务。也可以说“参考 Kico，帮我查这个字段”。 |
| `Kico评审：这个同步方案在哪些情况下会漏数据？` | 有证据的评审发现和建议。 |
| `Kico吞噬` | 在发出口令的会话里，提炼经过验证、可复用的经验并直接写入 Kico。 |
| `Kico自检：这条规则是不是在两个地方各维护了一遍？` | 只读复核 Kico 自身，给出证据和建议。 |
| `Kico入库：把这条已验证的经验补进文档规范 Skill。` | 按维护规则把指定的成熟经验写入 Kico。 |

### 按当前问题选 Skill

表格用于直达具体 Skill；下图按当前任务展示完整路由，不表示必须依次完成这些任务。

| 问题类别 | 当前需要 | Skill |
| --- | --- | --- |
| 需求与设计 | 解释字段、公式或陌生方案，明确阻塞原因与待决选择 | [bridge-ai-knowledge-gaps](skills/bridge-ai-knowledge-gaps/SKILL.md) |
| 需求与设计 | 评审企业审批、OA/BPM 需求与原型 | [review-enterprise-workflow-design](skills/review-enterprise-workflow-design/SKILL.md) |
| 需求与设计 | 编写需求与设计文档，选择业务层级图、交互图和 ER 图 | [evolve-design-docs](skills/evolve-design-docs/SKILL.md) |
| 需求与设计 | 设计或精简桌面 App 界面，核对键盘导航、排版、状态反馈与位置恢复 | [refine-desktop-interactions](skills/refine-desktop-interactions/SKILL.md) |
| 需求与设计 | 初始化项目文档目录、AI 入口与技术栈经验位置 | [initialize-project-docs](skills/initialize-project-docs/SKILL.md) |
| 需求与设计 | 规范项目文档编号、登记处、本地测试资料与归档 | [standardize-project-docs](skills/standardize-project-docs/SKILL.md) |
| 需求与设计 | 评审新增表、字段与数据库迁移的必要性和范围 | [review-persistence-schema](skills/review-persistence-schema/SKILL.md) |
| 需求与设计 | 清理发散讨论，形成可开发的当前基线 | [converge-requirement-docs](skills/converge-requirement-docs/SKILL.md) |
| 需求与设计 | 独立核验外部评审意见或缺陷报告 | [evaluate-external-review](skills/evaluate-external-review/SKILL.md) |
| 数据链路 | 核验同步换源、字段归属、增量与旧数据退出 | [verify-data-sync-contract](skills/verify-data-sync-contract/SKILL.md) |
| 数据链路 | 按实际调用链决定字段或计算改哪一层 | [trace-data-change-path](skills/trace-data-change-path/SKILL.md) |
| 启动与联调 | 快速启动陌生项目，避免逐错试错 | [start-unfamiliar-project-fast](skills/start-unfamiliar-project-fast/SKILL.md) |
| 启动与联调 | 保持本地环境可用，持续联调、修复与验证 | [run-local-debug-loop](skills/run-local-debug-loop/SKILL.md) |
| 交测与验收 | 积累缺陷识别树，交测前主动自查 | [review-cross-layer-bugs](skills/review-cross-layer-bugs/SKILL.md) |
| 交测与验收 | 浏览器走查、原型覆盖统计与等待卡顿处理 | [run-ai-ui-walkthrough](skills/run-ai-ui-walkthrough/SKILL.md) |
| 交测与验收 | 基于 AI 走查证据，引导开发人员理解业务并亲自验收 | [ai-guided-walkthrough](skills/ai-guided-walkthrough/SKILL.md) |
| 交测与验收 | 建立多页面、多角色的人工验收进度清单 | [track-manual-ui-acceptance](skills/track-manual-ui-acceptance/SKILL.md) |
| 经验维护 | 判断会话养料、修订 Skill、复核经验库自身 | [kico-skill-curator](skills/kico-skill-curator/SKILL.md) |

Agent 只应加载与当前问题有关的最少内容。仓库经验提供判断框架，不能替代当前任务的正式需求、真实代码和验证结果。

```mermaid
flowchart LR
    Q{"当前任务是什么？"}
    Q --> A["需求与设计"]
    A --> A1["解释陌生问题、说明阻塞与待决事项<br/>bridge-ai-knowledge-gaps"]
    A --> A2["评审企业审批设计<br/>review-enterprise-workflow-design"]
    A --> A3["业务结构与设计图<br/>evolve-design-docs"]
    A --> A9["桌面界面与操作反馈<br/>refine-desktop-interactions"]
    A --> A8["初始化项目文档目录<br/>initialize-project-docs"]
    A --> A7["编号、归属与本地测试<br/>standardize-project-docs"]
    A --> A6["评审表与字段变更<br/>review-persistence-schema"]
    A --> A4["收敛需求文档<br/>converge-requirement-docs"]
    A --> A5["核验外部意见或缺陷报告<br/>evaluate-external-review"]
    Q --> B["数据链路"]
    B --> B1["核验同步契约<br/>verify-data-sync-contract"]
    B --> B2["确定数据改动落点<br/>trace-data-change-path"]
    Q --> C["启动与联调"]
    C --> C1["快速启动陌生项目<br/>start-unfamiliar-project-fast"]
    C --> C2["持续本地联调<br/>run-local-debug-loop"]
    Q --> D["交测与验收"]
    D --> D1["缺陷识别成长树与交测前自查<br/>review-cross-layer-bugs"]
    D --> D2["浏览器走查与原型覆盖<br/>run-ai-ui-walkthrough"]
    D --> D3["引导开发人员业务验收<br/>ai-guided-walkthrough"]
    D --> D4["人工验收跟踪<br/>track-manual-ui-acceptance"]
    Q --> E["经验维护"]
    E --> E1["判断养料与复核自身<br/>kico-skill-curator"]
```

## 内容原则

1. **通用化**：公开内容不依赖某个项目背景才能理解。
2. **可验证**：明确区分事实、推断、建议和假设。
3. **持续修订**：发现新证据时更新既有结论，不保留互相冲突的过时口径。
4. **判断优先**：只记录会改变决策的适用条件、依据和失败模式，而不是项目流水账或常识清单。
5. **公开安全**：任何项目名称、路径、原文、代码、截图、日志和数据都不进入 Git。

## 仓库结构

```text
skills/      可被 Agent 直接执行的工作方法
scripts/     内容安全与质量检查
.local/      本地观察状态和项目证据（Git 忽略）
```

日常使用从 `AGENTS.md` 路由到相应 Skill。新经验优先更新现有 Skill，不另建平行的文章入口。

## 养料与成长

在开发会话里说 `Kico吞噬`，就授权从该会话提炼成熟经验并写入 Kico。“本次是否可以给 Kico 提供养料？”只做评估。一次反例也可能让旧方法得到修正。

```mermaid
flowchart LR
    S["现有 Skill"] -->|"用于开发"| D["开发、验证、会话收尾"]
    D --> J["判断经验能否改变后续决定"]
    J -->|"证据充分且已授权"| U["修订、合并或新增 Skill"]
    U --> S
    S -->|"按请求或维护规则复核自身"| R["复核 Kico 的规则、入口和 Skill"]
    R -->|"找到方法缺口和反例"| J
    R -->|"发现仓库自身问题且已授权"| F["修正仓库规则或入口"]
    F -->|"沿实际入口复核"| R
```

成长体现在下一次能识别或处理什么问题。例如，把过去修过的个案提炼为交测前可主动识别的一类错误，是一次可以验证的能力变化。日常变化和经验去向可在 [更新日志](CHANGELOG.md) 追溯。养料的判断和自我复核见 [经验维护 Skill](skills/kico-skill-curator/SKILL.md)，内容规范与公开边界见 [贡献规则](CONTRIBUTING.md)。
