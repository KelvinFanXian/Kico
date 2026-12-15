#!/usr/bin/env python3
"""Create missing project-documentation entrypoints without replacing existing files."""

import argparse
import re
import shutil
import subprocess
from pathlib import Path


def planned_files(name, with_change, stacks):
    change_link = "- [change/](change/README.md) 跟踪跨主题变更。\n" if with_change else ""
    experience_link = "- [技术栈经验](experience/README.md) 按实际使用的技术栈查证。\n" if stacks else ""
    files = {
        "README.md": f"""# {name}

## 文档入口

- [docs/](docs/README.md) 业务故事、需求、设计与验证资料。
- [debug/](debug/README.md) 可复用的问题排查记录。
- [concept/](concept/README.md) 跨故事的稳定概念与口径。
{change_link}- [ai/](ai/rules.md) Agent 阅读入口、长期约束与已核实基线。
""",
        "AGENTS.md": """# 文档工作入口

遵守适用的上级规则，按 [项目导航](README.md) 和 [资料索引](ai/rules.md) 选读。`ai/local.md` 仅存本机配置，禁止提交或复制到共享文档。
""",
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
        "ai/rules.md": f"""# Agent 资料索引

协作规则见 [AGENTS.md](../AGENTS.md)。按[项目导航](../README.md)查需求、排查记录和稳定概念。

- [长期约束](memory.md) 已确认的跨任务业务约束。
- [项目与技术基线](baseline.md) 已核实的系统边界、运行单元与依据。
{experience_link}""",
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
        files["README.md"] += "- [技术栈经验](ai/experience/README.md) 按技术栈归档已验证的方法。\n"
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
    path = root / relative
    current = root
    for part in Path(relative).parts:
        current /= part
        if current.is_symlink():
            raise ValueError(f"拒绝通过符号链接写入：{current}")
        if current.exists() and not (current.is_file() if current == path else current.is_dir()):
            raise ValueError(f"路径类型冲突：{current}")
    return path


def ignore_append(path):
    data = path.read_bytes() if path.exists() else b""
    ignored = local_config_ignored(path.parent)
    # Git 按优先级解释反选。尚未建仓时保守地把规则放在反选之后。
    lines = [line.rstrip() for line in data.splitlines()]
    for line in reversed(lines):
        if ignored is None and line.startswith(b"!"):
            break
        if ignored is not False and line in (b"/ai/local.md", b"ai/local.md"):
            return b""
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    separator = b"" if not data or data.endswith((b"\n", b"\r")) else newline
    return separator + b"/ai/local.md" + newline


def local_config_ignored(root):
    """Return Git's effective ignore decision, or None outside a worktree."""
    if not shutil.which("git"):
        return None

    def git(*args, stdin=None):
        return subprocess.run(["git", *args], cwd=root, capture_output=True, input=stdin)

    prefix = git("rev-parse", "--show-prefix")
    if prefix.returncode:
        return None
    tracked = git("ls-files", "--", "ai/local.md")
    if tracked.returncode:
        raise ValueError("无法核实 ai/local.md 的跟踪状态")
    if tracked.stdout:
        raise ValueError("ai/local.md 已被跟踪，追加忽略规则无法保护它。请先核对索引。")
    match = git("check-ignore", "-v", "-z", "--no-index", "--stdin", stdin=b"ai/local.md\0")
    if match.returncode == 1:
        return False
    if match.returncode:
        raise ValueError("无法核实 ai/local.md 的忽略规则")
    source, _, pattern, _ = match.stdout.split(b"\0", 3)
    if source == prefix.stdout[:-1] + b"ai/.gitignore" and pattern.startswith(b"!"):
        raise ValueError("ai/.gitignore 的反选覆盖了上级忽略规则，请先核对。")
    return not pattern.startswith(b"!")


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
    name = " ".join((args.name or root.name).splitlines()).strip()
    if not name:
        parser.error("project name cannot be empty")

    stacks = list(dict.fromkeys(args.stack))
    for stack in stacks:
        if not re.fullmatch(r"[a-z][a-z0-9-]*", stack) or stack == "readme":
            parser.error(f"invalid --stack value: {stack!r}")

    files = planned_files(name, args.with_change, stacks)
    paths = [(relative, content, checked_path(root, relative)) for relative, content in files.items()]
    ignore = checked_path(root, ".gitignore")
    checked_path(root, "ai/local.md")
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
