#!/usr/bin/env python3
"""Check Kico's two Skill indexes and local Markdown links, including anchors."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def anchors(markdown):
    result = set(re.findall(r'<a\s+(?:name|id)="([^"]+)"', markdown))
    for title in re.findall(r"^#{1,6} +(.+)$", markdown, re.M):
        result.add(re.sub(r"[^\w -]", "", title.strip().lower()).replace(" ", "-"))
    return result


def main():
    errors = []
    files = [*ROOT.glob("*.md"), *ROOT.glob("skills/**/*.md")]
    fence = re.compile(r"^```.*?^```[ \t]*$", re.M | re.S)
    raw = {p: p.read_text(encoding="utf-8") for p in files}
    docs = {p: fence.sub("", body) for p, body in raw.items()}
    targets = {p: anchors(body) for p, body in docs.items()}
    skills = set(ROOT.glob("skills/*/SKILL.md"))
    if not skills:
        errors.append("没有找到 Skill")
    for p in sorted(skills):
        metadata = docs[p].partition("\n---\n")[0]
        name = re.search(r"^name:[ \t]*(\S+)[ \t]*$", metadata, re.M)
        if not name or name[1] != p.parent.name:
            errors.append(f"{p.relative_to(ROOT)} 的 name 与目录不一致")

    count = 0
    for p, body in docs.items():
        for link in re.findall(r"\]\(([^\s)]+)\)", body):
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            count += 1
            dest = (p.parent / unquote(url.path)).resolve() if url.path else p
            if ROOT not in dest.parents or not dest.exists():
                errors.append(f"{p.relative_to(ROOT)} 文件不存在或越界 {link}")
            elif url.fragment and unquote(url.fragment) not in targets.get(dest, set()):
                errors.append(f"{p.relative_to(ROOT)} 找不到锚点 {link}")

    commands = set(re.findall(r"`(Kico[\u4e00-\u9fff]{2})`", docs.get(ROOT / "AGENTS.md", "")))
    diagrams = "\n".join(fence.findall(raw.get(ROOT / "README.md", "")))
    shown = set(re.findall(r"Kico[\u4e00-\u9fff]{2}", diagrams))
    if not commands or commands != shown:
        errors.append(f"README 图与 Agent 入口的口令不一致 {sorted(commands ^ shown)}")

    for filename, section in (("README.md", "按当前问题选 Skill"), ("AGENTS.md", "仓库 Skill 路由")):
        index = docs.get(ROOT / filename, "").partition(f"## {section}\n")[2]
        if filename == "AGENTS.md":
            index = index.partition("\n## ")[0]
            for label, slug in re.findall(r"\[([^\]]+)\]\(skills/([^/]+)/SKILL\.md\)", index):
                if label != slug:
                    errors.append(f"Agent 路由名称与目标不符 {label} → {slug}")
        routes = re.findall(r"\]\((skills/[^/]+/SKILL\.md)\)", index)
        for p in sorted(skills):
            route = p.relative_to(ROOT).as_posix()
            if routes.count(route) != 1:
                errors.append(f"{filename} 应恰有一个直达入口 {route}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"两个入口均覆盖 {len(skills)} 个 Skill，{count} 个本地链接及其锚点检查通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
