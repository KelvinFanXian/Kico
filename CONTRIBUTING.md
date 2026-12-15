# 贡献经验

先按[访问模式](AGENTS.md#先判断访问模式)确认可以写入。用一个反例说明原做法会漏掉什么，再给一个正常样本，确认新规则不会误判。

## 写入哪里

以桌面任务完成后结果区空白为例。如果[异步结果验收用例](skills/review-cross-layer-bugs/SKILL.md#async-result-first-render)已有区分首次绘制与后续替换的方法，评审界面时却找不到它，只需从[状态反馈](skills/refine-desktop-interactions/SKILL.md#状态反馈与布局)补一条直达链接。新证据改变了预期时才修订用例。其他情况见[经验维护](skills/kico-skill-curator/SKILL.md#判断会话里有没有养料)。

- [README](README.md#按当前问题选-skill) 的图让人按问题找到方法，图下提供链接。图中每个分支读完都应知道下一步做什么。
- [Agent 路由](AGENTS.md#仓库-skill-路由)写触发条件和路径。用两个相近任务试选，确认能读到对应的 `SKILL.md`。
- [更新日志](CHANGELOG.md)只记经验归属、变动和影响。

## 本地观察记录

原件留在来源项目。确需记录时，在 Git 忽略的 `.local/` 下按需使用 `observations/` 保存观察和验证状态，`sources/` 保存来源索引，`sessions/` 保存会话进度。可将需在本机拦截的专有词逐行放在 `.local/private-patterns.txt`，空行和以 `#` 开头的注释会跳过。

## 发布前自检

核对[公开边界](AGENTS.md#经验进入公开区)。从两个入口走到正文，改过图时查看 Mermaid 的实际渲染。仅暂存本次已审阅的改动，再运行以下命令。

```bash
python3 scripts/check-navigation.py
scripts/check-public-content.sh
git diff --check
git diff --cached --check
git diff --cached
```

导航检查读取工作区，核对图中的口令、两份索引以及 Markdown 相对链接、标题和显式锚点。公开内容检查扫描暂存区与工作区的文本，包含未忽略的新文件。仍需逐项检查暂存差异中的项目标识、原始数据和只在原项目成立的假设。

修改检查或初始化脚本时，运行 `python3 scripts/test_tools.py`。测试使用临时 Git 仓库，不需要网络或业务资料。
