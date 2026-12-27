#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# MIT License — OpenRDHub community infrastructure
"""仓库结构、元数据与红线自检脚本（零第三方依赖）。"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOLUTIONS = os.path.join(ROOT, "solutions")
LINKS = os.path.join(SOLUTIONS, "links.json")
README = os.path.join(ROOT, "README.md")

REQUIRED_FRONTMATTER = ("team", "solution", "status", "license", "summary")
FORBIDDEN_NAME_PARTS = (
    "授权委托书",
    "更正函",
    "待撤",
    "报名问卷",
    "测试证明",
    "报价单",
)
FORBIDDEN_EXTS = (".m4a", ".mp4")
SHOP_DOMAINS = ("detail.tmall.com", "item.taobao.com")


def parse_frontmatter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    if not m:
        return None
    meta = {}
    for line in m.group(1).splitlines():
        line = re.sub(r"\s+#.*$", "", line).strip()
        kv = re.match(r"^([a-zA-Z_]+)\s*:\s*(.+?)\s*$", line)
        if kv:
            meta[kv.group(1).lower()] = kv.group(2).strip().strip('"').strip("'")
    return meta


def main():
    errors = []
    warnings = []

    # 1. 根 README 标记与常见错链检查
    if not os.path.isfile(README):
        errors.append("缺少根目录 README.md")
    else:
        readme_text = open(README, encoding="utf-8").read()
        for marker in ("<!-- SOLUTIONS_INDEX_START -->", "<!-- SOLUTIONS_INDEX_END -->"):
            if marker not in readme_text:
                errors.append(f"README.md 缺少索引标记：{marker}")
        if "../../issues/" in readme_text:
            errors.append("README.md 含错误相对路径 '../../issues/'（根目录应为 'issues/'）")

    # 2. 禁止提交敏感/争议/音视频文件名
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != ".git"]
        for fn in files:
            rel = os.path.relpath(os.path.join(root, fn), ROOT)
            if any(part in fn for part in FORBIDDEN_NAME_PARTS):
                errors.append(f"检测到敏感/内部文件名，请移出仓库：{rel}")
            if fn.lower().endswith(FORBIDDEN_EXTS):
                errors.append(f"禁止直接入库大体积音视频文件（请走授权确认后的外链/Release）：{rel}")
            if rel.startswith("docs/") and fn.endswith(".md"):
                content = open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read()
                for dom in SHOP_DOMAINS:
                    if dom in content:
                        errors.append(f"docs/ 中请勿放具体电商店铺直链（{dom}）：{rel}")

    # 3. 校验 solutions/links.json
    if os.path.isfile(LINKS):
        try:
            data = json.load(open(LINKS, encoding="utf-8"))
            entries = data.get("entries")
            if not isinstance(entries, list):
                errors.append("solutions/links.json 的 entries 必须是数组")
            else:
                for i, e in enumerate(entries):
                    for key in ("team", "solution", "status"):
                        if not e.get(key):
                            errors.append(f"solutions/links.json entries[{i}] 缺少字段：{key}")
                    if not e.get("license"):
                        warnings.append(f"solutions/links.json entries[{i}] 建议补充 license 字段")
        except json.JSONDecodeError as exc:
            errors.append(f"solutions/links.json JSON 解析失败：{exc}")

    # 4. 校验 solutions/<scheme>/README.md 的 frontmatter
    if os.path.isdir(SOLUTIONS):
        for name in sorted(os.listdir(SOLUTIONS)):
            d = os.path.join(SOLUTIONS, name)
            if not os.path.isdir(d) or name.startswith((".", "_")):
                continue
            rm = os.path.join(d, "README.md")
            if not os.path.isfile(rm):
                errors.append(f"solutions/{name}/ 缺少 README.md")
                continue
            meta = parse_frontmatter(rm)
            if meta is None:
                errors.append(f"solutions/{name}/README.md 缺少开头 YAML frontmatter")
                continue
            for key in REQUIRED_FRONTMATTER:
                if not meta.get(key):
                    errors.append(f"solutions/{name}/README.md frontmatter 缺少必填字段：{key}")

    # 5. 必有治理文件检查
    for must in ("LICENSE", "NOTICE.md", "CONTRIBUTORS.md", "VERSIONS.md", "CONTRIBUTING.md", "README.en.md", "docs/ip-and-attribution-guide.md"):
        if not os.path.isfile(os.path.join(ROOT, must)):
            errors.append(f"缺少必有治理文件：{must}")

    for w in warnings:
        print(f"WARN: {w}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    print("OK: all repository structure, metadata, and safety checks passed.")


if __name__ == "__main__":
    main()
