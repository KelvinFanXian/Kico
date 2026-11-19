#!/usr/bin/env python3
"""Create missing project-documentation entrypoints without replacing existing files."""

import argparse
import re
from pathlib import Path


def planned_files(name, with_change, stacks):
    experience_link = "- [ai/experience/](ai/experience/README.md)：按已确认技术栈存放项目经验。\n" if stacks else ""
    experience_rule = "- `ai/experience/`：按已确认技术栈分别记录本项目经验。\n" if stacks else ""
    files = {
        "README.md": f"""# {name}

## 文档入口

- [docs/](docs/README.md)：业务故事、需求、设计与验证资料。
- [debug/](debug/README.md)：可复用的问题排查记录。
- [concept/](concept/README.md)：跨故事的稳定概念与口径。
- [ai/](ai/rules.md)：AI 阅读入口、长期约束与已核实基线。
{experience_link}""",
        "docs/README.md": """# 业务文档

按项目已有约定组织故事、需求、设计与验证资料。新增主题时在此登记入口。
""",
        "debug/README.md": """# 排查经验

按问题主题建目录；同一主题再次发生时，在原文按时间追加。先写结论，再保留足以支撑结论的证据，并标明未验证项。

## 主题索引

暂无登记。新增主题时补日期、主题、一句话结论和链接。
""",
        "concept/README.md": """# 稳定概念与口径

收录跨故事反复需要、长期成立且有依据可复核的结论。每个问题一个文件；结论变化时更新原文件，并保留修改历史。一次性排障记录放在 `debug/`。

## 概念索引

暂无登记。新增概念时补链接和一句话结论。
""",
        "ai/rules.md": """# AI 文档工作规则

先读根目录 `README.md` 与适用的上级规则，再按任务进入 `docs/`、`debug/` 或 `concept/`。项目事实以已确认资料为准；未核实的推断不得写成当前规则。

- `docs/`：需求、设计与验证资料。
- `debug/`：按主题沉淀可复用排查结论，同题按时间追加。
- `concept/`：跨故事稳定口径，写清适用范围和依据。
- `ai/memory.md`：已确认的长期约束。
- `ai/baseline.md`：已核实的项目和技术基线。
{experience_rule}- `ai/local.md`：本机配置，必须由 `.gitignore` 排除，不写入共享文档。
""",
        "ai/memory.md": """# 长期约束

仅登记已确认、跨任务持续有效的项目约束；开始前依据项目资料填写。
""",
        "ai/baseline.md": """# 项目与技术基线

仅登记已核实的系统边界、运行单元和权威资料；开始前依据项目资料填写。
""",
    }
    if with_change:
        files["change/README.md"] = """# 跨主题变更

需要跨多个故事持续跟踪的变更在此登记；单一故事的进度仍回到对应业务文档。
"""
    if stacks:
        index = "# 技术栈经验\n\n只登记本项目实际在用且已有核验依据的技术栈。经验文件写明适用模块、版本、证据与失效边界。\n\n"
        index += "\n".join(f"- [{stack}]({stack}.md)" for stack in stacks) + "\n"
        files["ai/experience/README.md"] = index
        for stack in stacks:
            files[f"ai/experience/{stack}.md"] = f"""# {stack} 项目经验

## 适用范围与版本

依据项目配置核实后填写。

## 已验证经验

仅记录本项目已验证、会改变后续判断的经验；目前暂无登记。

## 证据与失效边界

新增经验时补充可复核的依据及不适用条件。
"""
    return files


def checked_path(root, relative):
    current = root
    for part in Path(relative).parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"拒绝通过符号链接写入：{current}")
    return current


def ignore_append(path):
    if not path.exists():
        return b"/ai/local.md\n"
    data = path.read_bytes()
    lines = {line.strip() for line in data.splitlines()}
    if b"/ai/local.md" in lines or b"ai/local.md" in lines:
        return b""
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    separator = b"" if not data or data.endswith((b"\n", b"\r")) else newline
    return separator + b"/ai/local.md" + newline


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, required=True, help="existing project documentation directory")
    parser.add_argument("--name", help="title for a new README (defaults to directory name)")
    parser.add_argument("--with-change", action="store_true", help="also create a cross-topic change index")
    parser.add_argument("--stack", action="append", default=[], help="verified technology stack slug; repeatable")
    parser.add_argument("--dry-run", action="store_true", help="show actions without writing")
    args = parser.parse_args()

    target = args.target.expanduser()
    if target.is_symlink() or not target.is_dir():
        parser.error("--target must be an existing directory, not a symbolic link")
    root = target.resolve()
    name = (args.name or root.name).replace("\n", " ").strip()
    if not name:
        parser.error("project name cannot be empty")

    stacks = list(dict.fromkeys(args.stack))
    for stack in stacks:
        if not re.fullmatch(r"[a-z][a-z0-9-]*", stack) or stack == "readme":
            parser.error(f"invalid --stack value: {stack!r}")

    files = planned_files(name, args.with_change, stacks)
    if not (root / "AGENTS.md").exists() and not (root / "CLAUDE.md").exists():
        files["AGENTS.md"] = """# 文档工作入口

处理本目录文档前先读 `README.md` 和 `ai/rules.md`，并遵守上级目录适用的项目规则。
"""

    paths = [(relative, content, checked_path(root, relative)) for relative, content in files.items()]
    ignore = checked_path(root, ".gitignore")
    for relative, _, path in paths:
        if path.exists() and not path.is_file():
            raise ValueError(f"目标文件名已被其他类型占用：{relative}")
    if ignore.exists() and not ignore.is_file():
        raise ValueError(".gitignore 不是普通文件")
    addition = ignore_append(ignore)

    for relative, content, path in paths:
        if path.exists():
            print(f"SKIP   {relative}")
            continue
        print(f"CREATE {relative}")
        if not args.dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("x", encoding="utf-8", newline="\n") as output:
                output.write(content)

    if addition:
        print("CREATE .gitignore" if not ignore.exists() else "APPEND .gitignore")
        if not args.dry_run:
            with ignore.open("ab") as output:
                output.write(addition)
    else:
        print("SKIP   .gitignore")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        raise SystemExit(str(error)) from error
