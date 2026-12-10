---
name: aicoding-skill-curator
description: Assess whether a development session can feed aicoding (给 aicoding 提供养料), distill validated methods into the right Skill, and apply relevant Skills to review aicoding itself. Also use when a reusable method emerges from repeated corrections; project-only findings and tentative ideas are not ready for inclusion.
---

# Aicoding Skill Curator

依据当前会话或仓库维护中的证据，说明它会改变下一次的哪个决定。访问模式和写入授权以 [AGENTS.md](../../AGENTS.md#先判断访问模式) 为准。用户明确授权维护后，在授权范围内处理。

## 判断会话里有没有养料

先问：**什么情况下，沿用旧做法会做错什么？这次哪项证据支持改用新的判断？** 可入库的方法须经过实际使用、纠错或对比，有脱离当前项目的复用场景，能说清适用边界。引用原记录中的实测时注明来源，与本轮亲自复现区分。

对照相关 Skill 后，再决定吸收方式：

- 已有方法缺少一个会改变判断的条件、反例或边界，修订原处。新证据推翻旧结论时，更新当前口径。
- 已有方法能处理该例，先查入口是否找得到、当时是否选用了它。入口漏掉触发场景就修入口；单次执行遗漏可直接反馈，不增加同义规则。
- 多处实质重叠时，建议合并，保留各自会改变判断的差异。只有独立触发且现有 Skill 容纳不下的方法才新增 Skill。

用户主动询问时，直接按证据回答。例如：

- **有养料**：以后遇到……时，先……，以免……。依据是……。建议修订……。
- **有线索，待验证**：目前看到……，还需要用……区分两种解释。
- **本次没有**：收获限于当前项目，或相关方法已覆盖这次判断。说明本轮对应的实际情况即可。

由 Agent 主动提醒时，在任务自然收口处提示一次成熟候选。相近发现合并说明，用户已拒绝或暂不处理就不反复提醒。

## 用 Skill 检查 aicoding 自身

显式维护或提交联动检查时，把 aicoding 当作当前项目。从有具体影响的问题出发，选读适用的已有或新修订 Skill，核对当前文档和实际入口。例如，按 [文档规范 Skill](../standardize-project-docs/SKILL.md#先分清内容的身份) 检查同一条操作规则是否由 README 和 Skill 各自维护，保留唯一权威位置，在入口留下必要摘要与链接。面向读者的必要摘要、Agent 路由和历史记录各有职责。

分清发现指向哪里。若是本仓库入口、规则或引用写错了，直接提出对应的仓库修订；若实际用例揭示 Skill 本身的缺口，就带着反例回到上面的养料判断。提交联动检查发现超出本次授权范围的整合，只提出建议。

## 更新后验证

创建或更新 Skill 时使用 `skill-creator`，遵守 [公开内容边界](../../AGENTS.md#经验进入公开区)。同步受影响的描述、索引和入口；关系图只在对应关系变了时调整。沿一个实际触发场景从入口找到目标规则，再用原反例和一个相邻的正常情形确认判断有区分度。合并或删除时确认有效的触发条件、依据、反例和边界仍可取得，已失效的说法能从历史追溯。

在 `CHANGELOG.md` 记录经验去向和下一次会改变的实际判断。后续使用如果出现相反证据，优先复核现有结论和适用边界。
