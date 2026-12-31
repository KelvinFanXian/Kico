# 更新日志

记录经验的去向与实际变化：是新增 Skill，还是归纳到已有 Skill。具体工作方法以对应 Skill 为准，提交细节通过 Git 历史追溯。

## 2026-12-31 · 验证菜单授权与局部隐藏

[浏览器走查](skills/run-ai-ui-walkthrough/SKILL.md#菜单授权与局部隐藏)补充如何选择能触发明细加载的样本，分别核对菜单授权、页面显示和请求行为，避免空样本造成误判。

## 2026-12-24 · 判断阶段完成与增量漏项

[状态跟踪首图](skills/standardize-project-docs/SKILL.md#状态跟踪首图)先回答约定范围是否完成，区分实现和验证。[同步契约](skills/verify-data-sync-contract/SKILL.md#再核三条路径)补充新增与已有记录的对照，以及跨窗口停用的查询验证。

## 2026-12-24 · 按需求规模整理开发文档

修订[开发交接](skills/converge-requirement-docs/SKILL.md#从需求整理到开发交接)，简单需求默认保留需求与设计，区分常规推理和需要追溯的取舍。[文档规范](skills/standardize-project-docs/SKILL.md#状态跟踪首图)明确修改历史与正文的顺序，简单进度可用表格跟踪。[修改历史](skills/standardize-project-docs/SKILL.md#何时更新修改历史)按业务影响升版，同一轮变更合并记录。共用查询与脚本用法归入[共用参考文档](skills/standardize-project-docs/SKILL.md#先分清内容的身份)。

## 2026-12-22 · ER 图关键字段补充中文注释

修订[需求与设计文档](skills/evolve-design-docs/SKILL.md#er-图关键字段的中文注释)，在字段名和键标记后注明业务含义。借阅示例区分内部标识与借阅证号、应还日期与实际归还日期。

## 2026-12-22 · ER 图表头分行显示物理表名和中文名

在[需求与设计文档](skills/evolve-design-docs/SKILL.md#er-图表名与中文名分行)中补充双行表头示例。物理表名在上，中文业务名在下，关系连线沿用原表名。

## 2026-12-22 · 按开发交接职责整理文档

在[收敛开发基线](skills/converge-requirement-docs/SKILL.md#从需求整理到开发交接)中补充需求基线、设计基线与决策记录的默认文件顺序，明确 README 导航、ER 图归属和旧目录迁移检查。

## 2026-12-18 · 用概念图组织术语与回忆练习

在[需求与设计文档](skills/evolve-design-docs/SKILL.md#用概念图帮助回忆术语)中补充术语概念图的选用条件，用反向读图区分同级、子类、组成与引用，用新场景区分看图识别和独立回忆。

## 2026-12-15 · 桌面程序默认支持常规快捷键

在[桌面交互](skills/refine-desktop-interactions/SKILL.md#桌面程序基本要求与常规快捷键)中补充固定模块按序切换、常用操作配键与焦点边界。验收从实际按键入口检查选中对象，避免只测切换函数而漏掉键位冲突。

## 2026-12-15 · 用首图展示进度和依赖

在[统一文档规范](skills/standardize-project-docs/SKILL.md#状态跟踪首图)补充状态跟踪页的识别方法，区分已完成、待确认、已知问题和待执行，避免将局部核对通过误报为整体验收完成。同步更新[项目文档入口](README.md#项目文档)和[任务路由](AGENTS.md#仓库-skill-路由)。

## 2026-12-15 · 吞噬时优先修订已有 Skill

修订[吞噬当前会话](skills/kico-skill-curator/SKILL.md#吞噬当前会话)，同步[口令入口](AGENTS.md#kico-使用入口)和[养料与成长图](README.md#养料与成长)。每次先核对最接近的已有 Skill，同一判断的新条件或反例在原处补充。只有触发场景独立且现有 Skill 无法容纳时才新增。

## 2026-12-15 · 按人的问题和 Agent 的判断重整经验库

保留 18 个 Skill 的标识与路径。人从 [README 的 Mermaid 图](README.md#按当前问题选-skill)找方法，Agent 从[访问模式](AGENTS.md#先判断访问模式)进入[任务路由](AGENTS.md#仓库-skill-路由)。两边共用正文。

| 处理方式 | 当前归属 | 具体变化 |
| --- | --- | --- |
| 修订入口与维护方法 | [经验维护](skills/kico-skill-curator/SKILL.md)、[发布前检查](CONTRIBUTING.md#发布前自检) | 区分入口难找、判断缺失和单次漏执行。检查两边的口令、Skill 与锚点，公开检查覆盖暂存区和工作区，命中时只列文件名 |
| 精简解释和评审方法 | [解释技术结论](skills/bridge-ai-knowledge-gaps/SKILL.md)、[审批设计](skills/review-enterprise-workflow-design/SKILL.md) | 用同一组数量在不同时间点的差异核验公式，用未读抄送和交错撤销核对流程职责 |
| 调整文档职责 | [初始化](skills/initialize-project-docs/SKILL.md)、[文档规范](skills/standardize-project-docs/SKILL.md)、[设计视图](skills/evolve-design-docs/SKILL.md)、[基线收敛](skills/converge-requirement-docs/SKILL.md) | 分开目录、登记处、选图与变更影响。修复可选索引、模板变量和本机配置忽略规则 |
| 修订运行与修复方法 | [首次启动](skills/start-unfamiliar-project-fast/SKILL.md)、[持续联调](skills/run-local-debug-loop/SKILL.md) | 分开首次启动与新版本接管的证据。已授权边查边修时按影响直接处理 |
| 细化交互与验收 | [桌面交互](skills/refine-desktop-interactions/SKILL.md)、[交测自查](skills/review-cross-layer-bugs/SKILL.md)、[浏览器走查](skills/run-ai-ui-walkthrough/SKILL.md)、[引导验收](skills/ai-guided-walkthrough/SKILL.md)、[人工进度](skills/track-manual-ui-acceptance/SKILL.md) | 核对重排后的操作对象，保留异步显示用例直达入口。区分 Agent 观察、本人确认和变更后待复验 |
| 明确相邻场景的触发条件 | [外部评审](skills/evaluate-external-review/SKILL.md)、[字段取值](skills/trace-data-change-path/SKILL.md)、[同步契约](skills/verify-data-sync-contract/SKILL.md) | 区分核验外部诊断、追踪页面取值和判断同步覆盖范围 |

## 2026-12-14 · 补齐桌面异步结果验收入口

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 从桌面交互评审入口查找异步结果区的验收用例 | **修订已有 Skill 入口** | [桌面 App 交互](skills/refine-desktop-interactions/SKILL.md#状态反馈与布局) | 直接跳到[任务完成后不动键鼠的验收用例](skills/review-cross-layer-bugs/SKILL.md#async-result-first-render) |

## 2026-12-11 · 补充桌面 App 界面设计与交互验收

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 紧凑界面容易混淆键盘焦点、已打开对象与后台真实状态，多步图示也可能错配同名步骤 | **扩充已有 Skill** | [refine-desktop-interactions](skills/refine-desktop-interactions/SKILL.md) | 用真实键鼠操作核对焦点、候选、工作区身份及状态切换。用控件归属、同尺寸样本和步骤位置核对排版与图示 |
| 已有结果的任务完成后，结果区域要等用户点击才显示 | **增强已有 Skill** | [review-cross-layer-bugs](skills/review-cross-layer-bugs/SKILL.md#交测前使用识别树) | 验证数据到达后的首次绘制与后续替换，观察期间保持键鼠静止 |

## 2026-12-11 · 精简桌面 App 的界面与操作反馈

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 隐藏界面元素后，命令还能执行，目标却变得难以辨认。过渡动画和重启也各有容易漏验的状态 | **新增 Skill** | [refine-desktop-interactions](skills/refine-desktop-interactions/SKILL.md) | 按操作线索判断可移除的提示，验证光标与操作对象、窗口拖动与选区、双向动画中间帧及进程重启后的恢复位置 |

## 2026-12-11 · 明确 Kico吞噬的写入动作

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 吞噬口令被执行成只读建议，导致成熟经验仍需再下达一次入库命令 | **修订现有入口与 Skill** | [两字口令](README.md#两字口令)、[吞噬当前会话](skills/kico-skill-curator/SKILL.md#吞噬当前会话) | 在发出口令的会话内读取证据，直接将成熟经验写入 Kico。询问是否有养料仍只读 |

## 2026-12-11 · 切换到 Kico 仓库地址

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 口令名称已经更新，克隆路径和经验维护 Skill 仍沿用旧名 | **统一现有入口与标识** | [两字口令](README.md#两字口令)、[使用入口](AGENTS.md#kico-使用入口)、[经验维护 Skill](skills/kico-skill-curator/SKILL.md) | 仅用 Kico 作为口令前缀，统一克隆地址、本地目录和经验维护 Skill 标识 |

## 2026-12-11 · 更名为 Kico

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 经验库名称较长，日常口令需要更短的前缀 | **更新现有入口与 Skill** | [两字口令](README.md#两字口令)、[入口规则](AGENTS.md#kico-使用入口)、[经验维护 Skill](skills/kico-skill-curator/SKILL.md) | 公开名称与默认口令前缀统一为 Kico，旧名仍走同一套规则 |

## 2026-12-11 · 登记两字口令

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 开发各阶段需要简短且能区分交付与权限的调用方式 | **修改现有入口与 Skill** | [两字口令](README.md#两字口令)、[入口规则](AGENTS.md#kico-使用入口)、[经验维护 Skill](skills/kico-skill-curator/SKILL.md) | 登记问策、应用、评审、吞噬、自检、入库，保留原有自然说法，按明确指代与证据判断是否入库 |

## 2026-12-10 · 补齐只读自检入口

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 会话收尾同时请求养料评估和自检，原自检说明只列了维护与提交联动 | **修订已有 Skill** | [自我复核](skills/kico-skill-curator/SKILL.md#用-skill-检查自身) | 明确按用户请求独立开展只读自检，两项同时请求时分别回答，写入仍按访问权限判断 |

## 2026-12-10 · 会话养料与经验库的自我修订

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 开发会话收尾需要一个可直接调用的经验判断入口 | **增强已有 Skill** | [kico-skill-curator](skills/kico-skill-curator/SKILL.md#判断会话里有没有养料) | 依据证据区分可沉淀、待验证和无候选；已有方法覆盖时先查入口或使用情况，按下次要改变的决定选择修订、合并或新增 |
| 仓库维护发现的重复与冲突，可用仓库已有方法判断其归属 | **修改现有方法** | [整合检查](AGENTS.md#提交联动的每日整合检查)、[自我复核](skills/kico-skill-curator/SKILL.md#用-skill-检查自身) | 以本仓库为应用场景沿真实入口复核；区分仓库文档问题与 Skill 的通用缺口，修正来源并保留可追溯的历史 |
| README 与协作规则重复展开访问条件 | **收敛现有入口** | [README](README.md#给-agent-的入口)、[访问模式](AGENTS.md#先判断访问模式) | README 提供任务与收尾口令的发现路径，访问条件集中由 AGENTS.md 维护 |

## 2026-11-30 · 持续任务的进展、阻塞和决策沟通

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 用户没有跟进执行过程，看到局部字段或停顿提示时难以判断影响和下一步 | **增强已有 Skill** | [bridge-ai-knowledge-gaps](skills/bridge-ai-knowledge-gaps/SKILL.md#汇报进展阻塞或待决事项时) | 从目标和影响讲到可复查样本，一次请求一个业务决定，局部挂起时继续已授权的独立工作 |

## 2026-11-24 · 原型交互、过渡状态与测试数据

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 两个界面入口看起来不同，实际落点和业务作用相近 | **增强已有 Skill** | [run-ai-ui-walkthrough](skills/run-ai-ui-walkthrough/SKILL.md#判断原型交互是否等价) | 同角色、同状态核对去向、数据范围、权限和退出保护，等价时优先采用已确认的原型交互 |
| 界面稳定后的检查会漏掉刷新间隙和弹层退出时的问题 | **增强已有 Skill** | [review-cross-layer-bugs](skills/review-cross-layer-bugs/SKILL.md#交测前使用识别树) | 在操作回执与后续刷新之间检查可见和可用操作，验证关闭后立即重开 |
| 受验记录和前置样本的准备入口不同 | **修订已有 Skill** | [run-local-debug-loop](skills/run-local-debug-loop/SKILL.md#让回归有机会发现错误) | 按验收目标确定业务记录来源，记录授权准备的依赖样本及实际走查起点 |

## 2026-11-24 · 维护后自动提交并推送

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 维护说明分别记录了提交流程和主分支 | **明确现有规则** | [AGENTS.md](AGENTS.md#经验库维护模式必须由用户明确授权) | 在维护模式下，检查通过后由 Agent 用中文提交并自动推送 `main` |

## 2026-11-24 · 本地测试资料与设计图结构

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 本地方案、报告与证据迁移时容易混入业务基线编号或留下断链 | **增强已有 Skill** | [standardize-project-docs](skills/standardize-project-docs/SKILL.md) | 按确认的版本归档和独立编号，迁移时同步索引、相对链接及忽略边界 |
| 设计文档有 ER 图和页面路径，但读者仍看不清业务层级 | **增强已有 Skill** | [evolve-design-docs](skills/evolve-design-docs/SKILL.md) | 用业务层级图显式表达归属、逻辑分组和跨链路绑定，按读者问题选图 |

## 2026-11-24 · 真实任务探路与原型覆盖

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 功能复验通过后，仍难判断多层原型是否逐页对照 | **增强已有 Skill** | [run-ai-ui-walkthrough](skills/run-ai-ui-walkthrough/SKILL.md) | 先用真实任务探明范围，走查中按独立核对内容校正分母，有成对证据再增加分子，保留差异和待核项 |

## 2026-11-19 · 初始化项目文档目录

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 项目文档治理方法缺少可执行的目录初始化入口 | **新增 Skill** | [initialize-project-docs](skills/initialize-project-docs/SKILL.md) | 识别已有约定后补齐业务文档、排查、稳定概念与 AI 入口；按已确认技术栈分别建立项目经验位置，脚本只创建缺失文件并忽略本机 AI 配置 |

## 2026-11-17 · 核验外部缺陷与状态联动

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 外部缺陷报告中的现象、预期和归因可能分别成立或不成立 | **增强已有 Skill** | [evaluate-external-review](skills/evaluate-external-review/SKILL.md) | 核对预期依据、操作阶段和实际入口；部分成立时按证据改写处理目标，不沿报告方案直接修改 |
| 状态变更的表面结果可能掩盖关联对象仍受限 | **增强已有 Skill** | [review-cross-layer-bugs](skills/review-cross-layer-bugs/SKILL.md) | 区分中间态与终态的约束时机；反向或终止后检查关联对象及后续操作是否符合已确认规则 |
| 只记录单次缺陷处理，未把漏检变成下一轮主动识别能力 | **修订已有 Skill** | [review-cross-layer-bugs](skills/review-cross-layer-bugs/SKILL.md) | 按错误机制维护识别节点；重复缺陷先判断节点缺失、样本失效还是执行遗漏，再更新交测前自查 |

## 2026-11-12 · 建立项目文档治理方法

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 多文档协作中，事项编号易临时创造，来源、状态、基线和归档容易混淆 | **扩充并修订 Skill** | [standardize-project-docs](skills/standardize-project-docs/SKILL.md) | Q/DR/T/P/B 为初始类别；新类别或作用域可按唯一含义、无冲突、先注册后发号的规则扩展。补齐文档职责、来源映射、分析收敛及归档入口；项目专属码表不纳入通用规范 |

## 2026-11-11 · 收敛持久化结构的必要性判断

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 开发中曾将候选实体提前实施、重复保存当前资料，并在设计反馈后扩大类型与约束整改范围 | **新增 Skill** | [review-persistence-schema](skills/review-persistence-schema/SKILL.md) | 新表先判断独立身份与生命周期，新字段区分引用、快照和派生值；未审核模型不提前实施，整改按已证实的影响范围收敛，迁移以实际结构核验 |
| 本仓库原先没有明确的分支操作文档 | **修改现有方法** | [BRANCHING.md](BRANCHING.md)、[AGENTS.md](AGENTS.md)、[README.md](README.md) | 记录当前仅用 `main`，维护直接在主工作区进行；提交与推送前核对工作区和远端状态 |

## 2026-10-20 · 从 AI 走查到开发人员业务验收

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| AI 已走查功能，但开发人员尚未掌握业务流程或核对验收预期 | **新增 Skill** | [ai-guided-walkthrough](skills/ai-guided-walkthrough/SKILL.md) | 以已验证的入口、路径、状态和证据交接；逐个引导代表性场景，区分 AI 观察与人工确认，并对理解、实现、需求三种分歧分别处理 |

## 2026-10-20 · 恢复 README 的任务路由总览

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 类别流转图不能回答“当前任务该选哪个 Skill” | **修正现有入口** | [README.md](README.md#按当前问题选-skill) | 恢复“当前任务 → 问题类别 → 具体 Skill”的完整总览，保留表格作为可点击索引；图不再暗示固定交付顺序 |

## 2026-10-20 · 整合 README 的能力索引与关系图

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 能力表与全量路由图重复，改成阶段图又遗漏多数 Skill | **修正现有入口** | [README.md](README.md#按当前问题选-skill) | 表格按问题类别汇集全部 Skill 并保留直达链接；Mermaid 只表达类别之间的支持与反馈关系，两者不重复也不遗漏 |

## 2026-10-20 · 修复 README 的 Skill 路由图

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 上次整理把完整 Skill 路由图误换成仅含部分场景的交付链路图，削弱了入口导航 | **修正现有入口** | [README.md](README.md) | 恢复“当前任务 → 对应 Skill”的完整图，保持与能力索引一致；项目阶段关系不替代任务路由 |

## 2026-10-20 · 按第一基线收敛项目入口与重复内容

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 经验入库与图示原则过于流程化 | **修改现有方法** | [AGENTS.md](AGENTS.md)、[README.md](README.md) | 不为纯通用规则另造观察记录；按理解收益选用 Mermaid；长章节才要求结论先行，易误用结论才强调边界；README 的图从重复能力表改为展示常见交付链路 |
| 启动 Skill 的“慢动作”反面清单重复正面方法，且并行阈值过细 | **修订已有 Skill** | [start-unfamiliar-project-fast](skills/start-unfamiliar-project-fast/SKILL.md) | 保留预检、归因、低成本探针与并行判断，删除重复清单和固定秒数 |
| 设计文档 Skill 末尾的 Skill 维护条款与交付自检重复正文及仓库规则 | **修订已有 Skill** | [evolve-design-docs](skills/evolve-design-docs/SKILL.md) | 保留人读优先、ER 建模、图文分工和文档职责，移除重复的元规则与检查清单 |
| 本地 Debug Skill 的优先级样例可能覆盖项目既有口径 | **修订已有 Skill** | [run-local-debug-loop](skills/run-local-debug-loop/SKILL.md) | 明确优先沿用项目已有约定，P0–P3 仅作为无约定时的参考 |
| Skill 沉淀规则仍要求每次同步已改成示意关系的 README 图 | **修订已有 Skill** | [kico-skill-curator](skills/kico-skill-curator/SKILL.md) | 描述和总纲索引保持同步；关系图仅在涉及该场景时更新 |

## 2026-10-20 · 收敛 AI 浏览器走查的等待卡顿处理

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| Agent 在等页面或浏览器工具时停住、持续空等；原 Skill 偏重操作技巧 | **修订已有 Skill** | [run-ai-ui-walkthrough](skills/run-ai-ui-walkthrough/SKILL.md) | 等待先定完成信号和退出条件；超时后区分页面未就绪与工具未返回，核对状态后继续、换路径或报告受阻；弹层与输入技巧降为后续手段，移除固定重试次数和“零请求”通用口径 |

## 2026-10-20 · 升级交测前自查的核心判断

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 测试方向不应靠扩大场景清单，也不能只停留在抽象的“区分性样本” | **修订已有 Skill** | [review-cross-layer-bugs](skills/review-cross-layer-bugs/SKILL.md) | 先指出一种看似可用的错误实现，再设计让对错分叉的最小样本，并独立确定预期；用“重新带入”示例说明，原场景分类降为启发而非必测清单 |

## 2026-10-20 · 确立经验库第一基线

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 面向优秀模型的经验应提升判断，而非扩大规则面积或过度抽象 | **修改现有方法** | [AGENTS.md](AGENTS.md#第一基线信任模型提供关键判断)、[README.md](README.md)；具体 Skill 沉淀方法仍见 [kico-skill-curator](skills/kico-skill-curator/SKILL.md) | 新增内容须能指出它避免的具体错误决定；优先保留关键判断与区分性例子，不堆通用提醒或冗余限制 |

## 2026-10-20 · 改按测试工程师的缺陷清单提炼交测方向

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 两份模块缺陷清单中的测试步骤、复核和撤销误报经验 | **修订已有 Skill** | [review-cross-layer-bugs](skills/review-cross-layer-bugs/SKILL.md) | 从“跨层风险清单”改为“预期来源 → 区分性样本 → 多层证据 → 结果分类”；增加边界/异常组合、重复带入、改回原值、反向动作、不可构造用例及瞬时提示复核，并提供可直接输入给 Agent 的测试方向提示 |

上次新增此 Skill 时只参考了调整黑板摘要，未充分吸收测试工程师原始缺陷清单；本次纠正取材范围和使用重点。README 与 AGENTS 路由说明同步修订。

## 2026-10-20 · AI 浏览器走查的操作卡顿治理

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| AI 驱动浏览器逐页走查中的操作卡顿（弹层叠开误判、键入与设值时灵时不灵、把自动化失灵误判为页面缺陷） | **新增 Skill** | [run-ai-ui-walkthrough](skills/run-ai-ui-walkthrough/SKILL.md) | 走查前先产出带预期时间与超时动作的步骤计划；每步限时、等待设上限，卡住立刻检查页面与网络状态而非无限等待；失败两次换路径；先列全部弹层原始清单再重试；定位收窄到具体弹层内部；输入多路径互备并降级保主线；「零请求」式无破坏验证；以元素属性而非设值旁路为证据 |

来源与现象记录只存本地观察区。README 能力索引、Mermaid 路由图和 AGENTS 路由已加入 AI 走查卡顿入口。

## 2026-10-20 · 交测前的跨层缺陷自查

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 多模块调整黑板中的重复缺陷模式 | **新增 Skill** | [review-cross-layer-bugs](skills/review-cross-layer-bugs/SKILL.md) | 沿本轮变更的录入、接口、保存、展示和反向动作选高价值探针；优先查字段口径、非法值、权限引用、状态回写及 UI 可见性，不复制项目缺陷和未验证结论 |

README 能力索引、Mermaid 路由图和 AGENTS 路由已加入交测前自查入口。来源与状态只记在本地观察区。

## 2026-09-22 · 统一能力索引格式

README 的全部“使用入口”统一为可点击的 Skill 名称，直接链接对应 `SKILL.md`。本次为索引格式调整，没有新增或迁移 Skill 内容。

## 2026-09-22 · 补齐经验吸收与使用入口

| 原内容或经验 | 处理方式 | 当前归属 | 本次吸收要点 |
| --- | --- | --- | --- |
| 原笔记《按数据链路决定改动落点》 | **新增 Skill**，从原先归入的位置独立出来 | [trace-data-change-path](skills/trace-data-change-path/SKILL.md) | 实际接口与调用身份决定字段可达性；派生值核对已有口径、撤销和排序边界；紧急修复优先复用已验证的同语义实现 |
| 原笔记《ER 优先的文档演进方法》 | **归纳到已有 Skill** | [evolve-design-docs](skills/evolve-design-docs/SKILL.md) | 先概念 ER 再逻辑设计；对象生命周期与唯一性；事实归属、决策回写、图文分工和进度与设计分开 |
| 原笔记《从需求讨论收敛到开发基线》中的建模判断 | **归纳到已有 Skill** | [evolve-design-docs](skills/evolve-design-docs/SKILL.md) | 人工停用与上级状态分别保存；历史快照与当前主数据区分；多个修改入口共享冲突基准 |
| 同篇笔记中的需求收口与分阶段实施方法 | **归纳到已有 Skill** | [converge-requirement-docs](skills/converge-requirement-docs/SKILL.md) | 完整状态与局部变更先定口径；直通与审批共用生效逻辑；按模型、规则与冲突处理判断能否进入开发 |
| 整理后经验难以找到、压缩丢失判断依据 | **更新已有 Skill** | [kico-skill-curator](skills/kico-skill-curator/SKILL.md) | 整合时保留触发场景、依据、反例和边界，并同步描述、总纲索引与路由图 |

`bridge-ai-knowledge-gaps` 原有的数据链路段落改为指向新 Skill；README 能力索引、Mermaid 路由图与 AGENTS 路由均增加“按数据链路决定改动落点”的入口。新增本日志，后续有效更新同步记录内容去向。

## 2026-09-22 · 收敛重复笔记（60c4fd0）

移除 `notes/` 下上述三篇笔记及平行导航，将内容归入已有 Skill。其中数据链路经验当时压缩进 `bridge-ai-knowledge-gaps` 的复用门，但没有匹配的总纲入口，吸收也不充分；本日后续更新已按上表补齐并调整归属。

原文仍可通过 Git 历史恢复；当前内容以本日志链接的 Skill 为准。
