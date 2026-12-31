# Kico 工作约束

先完整读取本文件，确定访问模式，再按[仓库 Skill 路由](#仓库-skill-路由)选读。维护前读 [BRANCHING.md](BRANCHING.md) 并核实仓库、分支、工作区、worktree 和远端状态。

## 第一基线：信任模型，提供关键判断

**少了这条经验，下一次会在哪个具体场景做错什么？** 只记录会改变决定的条件、依据、反例或边界。优先用一个能区分对错的样本说明判断，给模型留下推理空间。能修订原处就不堆叠同义条款。

## 先判断访问模式

### 只读使用模式（默认）

仅提供目录、参考或应用经验、评审、自检、询问是否有养料，以及意图不清时，均只读 Kico。可以取得或更新干净的副本，除此之外不得创建、修改、删除、格式化、提交或推送库内内容，含 `.local/`。发现缺口只提建议。应用经验时，实际项目的执行范围取决于用户对该任务的授权。

### 经验库维护模式（必须由用户明确授权）

用户实际发出 `Kico吞噬`、`Kico入库`，或明确要求写入、修改、整理、演进 Kico 时生效。在其他项目的会话中也有效。写入范围仅限 Kico，业务项目只读。

1. 按[经验维护 Skill](skills/kico-skill-curator/SKILL.md)判断经验去向，遵守[公开边界](#经验进入公开区)。缺乏成熟经验或已有充分覆盖时说明原因，无需制造改动。
2. 有效更新同步 [CHANGELOG.md](CHANGELOG.md)，说明新增、归纳或修订了什么，链接当前归属。调整 Skill 时同步受影响的 README 图与链接、Agent 路由和描述。
3. 提交前做[每日整合检查](#提交联动的每日整合检查)，运行[发布前检查](CONTRIBUTING.md#发布前自检)，人工复核脱敏、可复用性、规则一致性与暂存差异。
4. 检查通过后在 `main` 中文提交本次变动，核对远端状态并自动执行 `git push origin main`，无需再次确认。检查失败、远端无法确认或无法快进、推送失败时保留现场，报告实际完成到哪一步。

## Kico 使用入口

识别两字口令和同义请求。主题缺省时结合当前会话判断。引用、举例和讨论口令本身不触发操作。

| 用户意图 | 执行范围 |
| --- | --- |
| `Kico问策` | 给出相关经验、适用条件和验证办法 |
| `Kico应用`、参考 Kico | 把经验用于当前已授权的任务 |
| `Kico评审` | 核对指定方案或结果，给出证据、发现和建议 |
| `Kico自检` | 只读复核经验库自身 |
| `Kico吞噬` | 从发出口令的会话提炼已验证的通用经验并直接写入 Kico。[优先修订已有 Skill，只有独立场景无法归入时才新增](skills/kico-skill-curator/SKILL.md#吞噬当前会话) |
| `Kico入库` | 核实用户指定的经验，成熟后写入 Kico |

从当前环境用户目录下的 `~/github/Kico` 找副本。按[接入说明](README.md#给-agent-的入口)和适用许可获取或快进更新，更新后读最新规则。有未提交改动、无法联网或权限不足时，使用实际可用的版本并说明限制。

## Skill 沉淀提醒

自检、吞噬、入库和养料评估均使用[经验维护 Skill](skills/kico-skill-curator/SKILL.md)。问“本次是否可以给 Kico 提供养料？”只做只读评估。与自检一起请求时分别回答。吞噬已有写入授权，无需再等入库口令。

一般任务中发现经过验证、可跨项目复用且会改变后续判断的方法时，先完成任务，在自然收口处简短询问一次。未经同意不写入。

## 仓库 Skill 路由

按当前要做的决定选择最匹配的一项，完整读取链接中的 `SKILL.md`。任务转入另一阶段时再按需补读。经验用于判断，项目事实以当前需求、代码和验证为准。无匹配时正常工作。

| 当前需要判断什么 | 读取 |
| --- | --- |
| 解释陌生技术、验证结论、说明阻塞或业务取舍 | [bridge-ai-knowledge-gaps](skills/bridge-ai-knowledge-gaps/SKILL.md) |
| 核验外部评审意见或缺陷报告的预期、归因与建议 | [evaluate-external-review](skills/evaluate-external-review/SKILL.md) |
| 审查企业审批、OA/BPM 原型中的概念混淆与平台范围 | [review-enterprise-workflow-design](skills/review-enterprise-workflow-design/SKILL.md) |
| 设计或精简桌面 App 的布局、常规快捷键、键盘导航、窗口交互与状态反馈 | [refine-desktop-interactions](skills/refine-desktop-interactions/SKILL.md) |
| 初始化或补齐项目文档目录、忽略规则及技术栈经验入口 | [initialize-project-docs](skills/initialize-project-docs/SKILL.md) |
| 判断何时更新修改历史与版本，规范状态跟踪首图、编号、登记处、测试资料、当前基线与归档的关系 | [standardize-project-docs](skills/standardize-project-docs/SKILL.md) |
| 组织需求与设计内容，用概念图记术语，选用业务层级图、概念或逻辑 ER 图（双行表头、关键字段中文注释）、页面视图 | [evolve-design-docs](skills/evolve-design-docs/SKILL.md) |
| 精简需求与设计基线、清理旧口径，判断能否编码及是否需要单独记录决策 | [converge-requirement-docs](skills/converge-requirement-docs/SKILL.md) |
| 启动陌生项目，取得首次构建或运行证据 | [start-unfamiliar-project-fast](skills/start-unfamiliar-project-fast/SKILL.md) |
| 保持本地联调可用，连续处理和复验缺陷 | [run-local-debug-loop](skills/run-local-debug-loop/SKILL.md) |
| 沿真实调用链决定字段展示、计算该改哪一层 | [trace-data-change-path](skills/trace-data-change-path/SKILL.md) |
| 核验新增表、字段、重复存储与迁移边界 | [review-persistence-schema](skills/review-persistence-schema/SKILL.md) |
| 同步换源、标识切换、字段覆盖、增量与退出规则 | [verify-data-sync-contract](skills/verify-data-sync-contract/SKILL.md) |
| 交测前自查，提炼已确认缺陷的识别方法与样本 | [review-cross-layer-bugs](skills/review-cross-layer-bugs/SKILL.md) |
| Agent 操作浏览器、验证菜单授权与局部隐藏、核对原型覆盖或排查走查卡顿 | [run-ai-ui-walkthrough](skills/run-ai-ui-walkthrough/SKILL.md) |
| 基于走查证据带开发人员理解和亲验代表性业务场景 | [ai-guided-walkthrough](skills/ai-guided-walkthrough/SKILL.md) |
| 按模块和角色记录人工验收及受影响项的复验进度 | [track-manual-ui-acceptance](skills/track-manual-ui-acceptance/SKILL.md) |
| 评估养料、修订 Skill 或复核 Kico 自身 | [kico-skill-curator](skills/kico-skill-curator/SKILL.md) |

## 经验进入公开区

当前有效的通用经验只放在 `skills/`。保留有依据的判断，区分事实、推断与建议。反例推翻旧结论时直接修订当前口径。必要的来源索引、验证状态和脱敏前观察只放在 Git 忽略的 `.local/`，通用规则可直接维护。原件留在原项目，禁止复制进 Kico。

禁止将以下内容写入 Git：

- 可识别实际公司、客户、项目、仓库、分支、工单或人员的信息。
- 本机绝对路径、内网地址、私有仓库地址、连接资料、账号、密钥、令牌、Cookie 或其他凭据。
- 业务原始数据、表结构原文、代码原件、需求原文、日志、截图、附件和仅在原项目语境下成立的观察。

## 内容质量

- 人从 [README](README.md) 的 Mermaid 图按问题选方法，Agent 从本文件按判断选 Skill。两处指向同一份正文。图展示选择与关系，图下提供直达链接，具体步骤和反例只在所属 Skill 维护。
- 长章节先给结论与整体关系，再补必要依据。对象、状态、流程或依赖用图更清楚时优先 Mermaid。删除已失效方案、重复解释和过程记录，保留必要边界。文档署名统一使用范显。

## 提交联动的每日整合检查

仅在维护模式下有有效更新准备提交时触发，不设定时任务。先读 `.local/maintenance/last-integration-check-date`，按 `Asia/Shanghai` 自然日判断，当天已检查就跳过。

按[用 Skill 检查自身](skills/kico-skill-curator/SKILL.md#用-skill-检查自身)复核 `AGENTS.md`、`README.md` 和 `skills/` 的重复、职责重叠、冲突、过时结论及过度拆分。检查后将当天日期以 `YYYY-MM-DD` 写入上述忽略文件。超出本次授权且确有价值的整合只提出申请，继续原提交。没有明确收益时保持安静。
