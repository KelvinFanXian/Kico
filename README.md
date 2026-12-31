# Kico

Kico 是从实际开发中提炼的编程经验库。每条经验都要能回答一个问题，**下次遇到什么情况，它会帮我避开哪个错误？**

[按口令使用](#两字口令) · [按问题看图选方法](#按当前问题选-skill) · [查看最近更新](CHANGELOG.md)

> 试一句「Kico问策，为什么任务显示完成，结果区还要点一下才出现？」

## 两字口令

```mermaid
flowchart LR
    A(["我想…"]) --> B["用经验解决问题"]
    A --> C["检查经验库"]
    A --> D["把经验写进 Kico"]
    B -->|"先听建议"| Q["Kico问策"]
    B -->|"直接用于当前任务"| U["Kico应用"]
    B -->|"检查方案或结果"| R["Kico评审"]
    C -->|"找重复、冲突和缺口"| S["Kico自检"]
    D -->|"从当前会话提炼"| F["Kico吞噬"]
    D -->|"指定一条经验"| W["Kico入库"]
    classDef default fill:#f1f5fa,stroke:#90a5be,color:#203650
    classDef use fill:#e6f4ee,stroke:#398467,color:#173f33
    classDef save fill:#fff1da,stroke:#b47929,color:#674215
    class Q,U,R,S use
    class F,W save
```

六个口令里，只有「吞噬」和「入库」授权写入 Kico。应用经验时，实际操作范围由当前任务决定。只想评估这次会话，问「本次能给 Kico 提供养料吗？」即可。

## 按当前问题选 Skill

[需求与设计](#需求与设计) · [项目文档](#项目文档) · [开发与联调](#开发与联调) · [交测与验收](#交测与验收) · [养料与成长](#养料与成长)

### 需求与设计

```mermaid
flowchart LR
    A(["哪里拿不准？"]) --> B["核实结论"]
    A --> C["设计取舍"]
    B -->|"字段或公式看不懂"| D["用样本核算"]
    B -->|"收到评审意见"| E["核对现象、预期与归因"]
    C -->|"审批流程"| F["分清谁办理、谁只收通知"]
    C -->|"桌面交互"| G["精简后能否认出操作目标"]
    C -->|"桌面快捷键"| H["常用操作能否用键盘完成"]
    classDef default fill:#f1f5fa,stroke:#90a5be,color:#203650
    classDef method fill:#e6f4ee,stroke:#398467,color:#173f33
    class D,E,F,G,H method
```

[解释技术结论](skills/bridge-ai-knowledge-gaps/SKILL.md) · [核验外部意见](skills/evaluate-external-review/SKILL.md) · [评审审批流程](skills/review-enterprise-workflow-design/SKILL.md) · [打磨桌面交互](skills/refine-desktop-interactions/SKILL.md) · [桌面程序基本要求与常规快捷键](skills/refine-desktop-interactions/SKILL.md#桌面程序基本要求与常规快捷键)

### 项目文档

```mermaid
flowchart LR
    A(["文档卡在哪里？"]) -->|"刚接手"| B["缺少阅读入口"]
    A -->|"多人维护"| C["同一问题有多份结论"]
    A -->|"设计中"| D["说不清对象和关系"]
    A -->|"准备开发"| E["需求、设计和旧方案混杂"]
    B --> F["补齐目录和索引"]
    C --> G["统一编号与登记处"]
    A -->|"跟踪进度"| J["看不出卡在哪里"]
    J --> K["简单列状态，复杂画依赖"]
    A -->|"学习术语"| L["相似概念容易混淆"]
    L --> M["按关系分组，换场景回忆"]
    D --> H["画清归属、关系与流程"]
    A -->|"读 ER 图"| N["表和关键字段表示什么？"]
    N --> O["library_card<br/>借阅证"]
    N --> P["card_no　借阅证号"]
    E --> I["精简基线，按需记决策"]
    classDef default fill:#f1f5fa,stroke:#90a5be,color:#203650
    classDef method fill:#e6f4ee,stroke:#398467,color:#173f33
    class F,G,H,I,K,M,O,P method
```

[初始化目录](skills/initialize-project-docs/SKILL.md) · [统一文档规范](skills/standardize-project-docs/SKILL.md) · [何时更新修改历史](skills/standardize-project-docs/SKILL.md#何时更新修改历史) · [状态跟踪首图](skills/standardize-project-docs/SKILL.md#状态跟踪首图) · [编写需求与设计](skills/evolve-design-docs/SKILL.md) · [ER 图双行表头](skills/evolve-design-docs/SKILL.md#er-图表名与中文名分行) · [关键字段中文注释](skills/evolve-design-docs/SKILL.md#er-图关键字段的中文注释) · [用概念图记术语](skills/evolve-design-docs/SKILL.md#用概念图帮助回忆术语) · [收敛开发基线](skills/converge-requirement-docs/SKILL.md) · [开发交接文档格式](skills/converge-requirement-docs/SKILL.md#从需求整理到开发交接)

### 开发与联调

```mermaid
flowchart LR
    A(["从哪里查起？"]) --> B["运行环境"]
    A --> C["数据链路"]
    B -->|"第一次启动"| D["定位构建与环境问题"]
    B -->|"持续联调"| E["确认正在运行哪个版本"]
    C -->|"页面缺值"| F["查实际请求与返回值"]
    C -->|"准备加表或字段"| G["确认事实归属和生命周期"]
    C -->|"切换上游"| H["核对记录身份、更新与退出"]
    classDef default fill:#f1f5fa,stroke:#90a5be,color:#203650
    classDef method fill:#e6f4ee,stroke:#398467,color:#173f33
    class D,E,F,G,H method
```

[首次启动](skills/start-unfamiliar-project-fast/SKILL.md) · [持续联调](skills/run-local-debug-loop/SKILL.md) · [追踪字段来源](skills/trace-data-change-path/SKILL.md) · [评审存储设计](skills/review-persistence-schema/SKILL.md) · [核验同步规则](skills/verify-data-sync-contract/SKILL.md)

### 交测与验收

```mermaid
flowchart LR
    A(["谁来验证？"]) --> B["开发者自查"]
    A --> C["Agent 走查"]
    A --> D["人工验收"]
    B -->|"用反例区分对错"| G["发现容易漏测的缺陷"]
    C -->|"操作真实页面"| F["记录走查证据"]
    D -->|"已有走查证据"| H["引导开发者亲验代表场景"]
    D -->|"按模块和角色核实"| E["记录本人确认的结果"]
    classDef default fill:#f1f5fa,stroke:#90a5be,color:#203650
    classDef human fill:#fff1da,stroke:#b47929,color:#674215
    classDef observed fill:#e6f4ee,stroke:#398467,color:#173f33
    class H,E human
    class F,G observed
```

[交测前自查](skills/review-cross-layer-bugs/SKILL.md) · [浏览器走查](skills/run-ai-ui-walkthrough/SKILL.md) · [菜单授权与局部隐藏](skills/run-ai-ui-walkthrough/SKILL.md#菜单授权与局部隐藏) · [引导开发者验收](skills/ai-guided-walkthrough/SKILL.md) · [跟踪人工进度](skills/track-manual-ui-acceptance/SKILL.md)

开头那个问题，用[桌面交互的状态反馈](skills/refine-desktop-interactions/SKILL.md#状态反馈与布局)判断界面该显示什么，再用[任务完成后不动键鼠的验收用例](skills/review-cross-layer-bugs/SKILL.md#async-result-first-render)检查首次显示与后续替换。

## 养料与成长

```mermaid
flowchart TD
    A(["一次纠错或实测"]) --> B["下次遇到什么情况会做错？"]
    B -->|"证据不足"| C["用样本验证"]
    B -->|"已验证且可复用"| D["先查最接近的已有 Skill"]
    D -->|"已覆盖，入口清楚"| I["直接复用"]
    D -->|"已覆盖，入口难找"| E["改入口"]
    D -->|"还缺判断"| J{"能在原处补全吗？"}
    J -->|"能"| F["优先修订已有 Skill"]
    J -->|"不能，且有独立触发场景"| G["新增 Skill"]
    E & F & G --> H["用原反例和正常情况复核"]
    classDef default fill:#f1f5fa,stroke:#90a5be,color:#203650
    classDef save fill:#fff1da,stroke:#b47929,color:#674215
    class E,F,G save
```

写入前先去除项目标识，只保留能改变判断的条件和例子。参见[经验维护](skills/kico-skill-curator/SKILL.md)、[贡献指南](CONTRIBUTING.md)和[更新日志](CHANGELOG.md)。

## 给 Agent 的入口

可把下面这段放进其他项目的 `AGENTS.md`，让 Agent 识别口令。

> 用户请求 Kico 问策、应用、评审、吞噬、自检、入库或同义操作时，先找当前用户目录下的 `~/github/Kico`。已有副本先读适用规则和 Git 状态，工作区干净且许可允许时只做快进更新。没有副本且许可允许时，执行 `git clone git@github.com:KelvinFanXian/Kico.git ~/github/Kico`。无法更新时说明实际使用的版本。完整读取 Kico 根目录的 `AGENTS.md`，按任务选读相应 Skill。引用和讨论口令时只解释含义。

仓库维护入口见 [Agent 路由与访问权限](AGENTS.md)和[分支管理](BRANCHING.md)。
