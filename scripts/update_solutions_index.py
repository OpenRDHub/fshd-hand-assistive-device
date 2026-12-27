#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# MIT License — OpenRDHub community infrastructure (adapted from ergou-yu@a29aa93)
"""重建 README.md 共建方案总览表格。

数据来源：
  1) solutions/*/README.md 的 YAML frontmatter（跳过以 . 或 _ 开头的目录）
  2) solutions/links.json 的 entries（独立仓库 / 比赛成果登记）

用法：
  python3 scripts/update_solutions_index.py          # 就地更新 README.md
  python3 scripts/update_solutions_index.py --check  # 仅检查是否已同步（不写入）
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
SOLUTIONS = os.path.join(ROOT, "solutions")
LINKS = os.path.join(SOLUTIONS, "links.json")

START = "<!-- SOLUTIONS_INDEX_START -->"
END = "<!-- SOLUTIONS_INDEX_END -->"


def parse_frontmatter(path):
    meta = {}
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        return meta
    m = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    if not m:
        return meta
    for line in m.group(1).splitlines():
        line = re.sub(r"\s+#.*$", "", line).strip()
        kv = re.match(r"^([a-zA-Z_]+)\s*:\s*(.+?)\s*$", line)
        if kv:
            meta[kv.group(1).lower()] = kv.group(2).strip().strip('"').strip("'")
    return meta


def esc(value):
    return (value or "—").replace("|", "\\|").strip() or "—"


def collect():
    rows = []
    # 来源 1：社区共建方案目录（跳过隐藏目录和 _template 等模板目录）
    if os.path.isdir(SOLUTIONS):
        for name in sorted(os.listdir(SOLUTIONS)):
            d = os.path.join(SOLUTIONS, name)
            if not os.path.isdir(d) or name.startswith((".", "_")):
                continue
            rm = os.path.join(d, "README.md")
            meta = parse_frontmatter(rm) if os.path.isfile(rm) else {}
            rows.append({
                "team": meta.get("team") or name.split("-")[0],
                "solution": meta.get("solution") or (name.split("-", 1)[1] if "-" in name else name),
                "status": meta.get("status") or "待补充",
                "license": meta.get("license") or "待标注",
                "summary": meta.get("summary") or "",
                "repo": meta.get("repo") or "",
                "demo": meta.get("demo") or "",
                "dir": name,
                "link_type": "dir",
            })

    # 来源 2：独立仓库 / 比赛成果登记表
    if os.path.isfile(LINKS):
        data = json.load(open(LINKS, encoding="utf-8"))
        for e in data.get("entries", []):
            rows.append({
                "team": e.get("team", "?"),
                "solution": e.get("solution", "?"),
                "status": e.get("status", "—"),
                "license": e.get("license", "见原仓"),
                "summary": e.get("summary", ""),
                "repo": e.get("repo", ""),
                "demo": e.get("demo", ""),
                "dir": "",
                "link_type": "links",
            })
    return rows


def render(rows):
    if not rows:
        return (
            "> 暂无已合入方案。欢迎查阅 [solutions/ 共建指南](solutions/README.md) "
            "提交新方案，或通过 [Issue](issues/new/choose) 登记独立仓库链接。"
        )
    lines = [
        "| 团队 | 方案 | 状态 | 协议 | 简介 | 入口 |",
        "|---|---|---|---|---|---|",
    ]
    for r in rows:
        links = []
        if r["link_type"] == "dir":
            links.append(f"[目录](solutions/{r['dir']})")
        if r["repo"]:
            links.append(f"[独立仓]({r['repo']})")
        if r["demo"]:
            links.append(f"[演示]({r['demo']})")
        cell = " · ".join(links) if links else "—"
        lines.append(
            f"| {esc(r['team'])} | {esc(r['solution'])} | {esc(r['status'])} | "
            f"{esc(r['license'])} | {esc(r['summary'])} | {cell} |"
        )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Check only without modifying README.md")
    args = parser.parse_args()

    if not os.path.isfile(README):
        print("ERROR: README.md not found", file=sys.stderr)
        sys.exit(1)

    text = open(README, encoding="utf-8").read()
    if START not in text or END not in text:
        print("ERROR: index markers missing in README.md", file=sys.stderr)
        sys.exit(1)

    block = f"{START}\n{render(collect())}\n{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)

    if new == text:
        print("index up to date")
        return

    if args.check:
        print("NOTICE: README.md solutions index is out of date (will refresh on merge to main)")
        sys.exit(0)

    open(README, "w", encoding="utf-8").write(new)
    print("README index updated")


if __name__ == "__main__":
    main()
