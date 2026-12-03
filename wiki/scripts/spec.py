#!/usr/bin/env python3
"""spec.md 的清单、状态与确认。

宪法由人定稿。本工具只负责：查缺、看状态、记录谁确认过、给新目录补骨架。
不批量生成规则正文——那样产出的是模板，不是宪法。
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

BUNDLE = Path(__file__).resolve().parent.parent
REPO = BUNDLE.parent

STATUS_LINE = re.compile(r"^status:\s*(\S+)\s*$", re.M)
CONFIRMED_BLOCK = re.compile(r"^confirmed:\s*\n(?:[ \t].*\n)*", re.M)
RULE = re.compile(r"^#{2,}\s+(R\d+)\s*(.+)$", re.M)

SKELETON = """---
type: Spec
title: {title}
description: TODO 一句话说明本层管什么。未写明的条款继承上级。
status: draft
extends: {extends}
generated:
  by: {by}
  at: {stamp}
review_after: 2027-06-01
---

# {title}

全库通用规则见 [{parent}]({extends})。

## R4 归属

TODO 什么进本层、什么不进。判据要能落到具体行为上，「比较特殊」不算判据。

## R2 不算证据

TODO 本层最常见的高估是什么。没有这一条，本层的判断无法被推翻。

## R5 禁止

TODO 至少写一条禁止项。只有鼓励的规则没有约束力。
"""


def spec_files() -> list[Path]:
    roots = [BUNDLE, REPO / "human"]
    found: set[Path] = set()
    for root in roots:
        if root.is_dir():
            found.update(p.resolve() for p in root.rglob("spec.md"))
    return sorted(found)


def folders_missing() -> list[Path]:
    have = {p.parent for p in spec_files()}
    out = []
    for index in sorted(BUNDLE.rglob("index.md")):
        folder = index.parent.resolve()
        if folder == BUNDLE or folder in have:
            continue
        out.append(folder)
    return out


def read_meta(path: Path) -> dict:
    text = path.read_text(encoding="utf-8-sig")
    if not text.startswith("---"):
        return {"status": "?", "confirmed": "", "rules": [], "extends": ""}
    head = text[3:].split("\n---", 1)[0]
    status = STATUS_LINE.search(head)
    who = re.search(r"^confirmed:\s*\n(?:[ \t]+.*\n)*?[ \t]+by:\s*(\S+)", head, re.M)
    extends = re.search(r"^extends:\s*(\S+)", head, re.M)
    rules = RULE.findall(text.split("\n---", 1)[-1])
    return {
        "status": status.group(1) if status else "?",
        "confirmed": who.group(1) if who else "",
        "rules": [n for n, _ in rules],
        "extends": extends.group(1) if extends else "",
    }


def show(path: Path) -> str:
    """仓库内显示相对路径，仓库外显示绝对路径。"""
    try:
        return str(path.relative_to(REPO))
    except ValueError:
        return str(path)


def cmd_check() -> int:
    missing = folders_missing()
    if missing:
        print(f"缺少 {len(missing)} 份 spec.md：")
        for folder in missing:
            print(f"  - {show(folder)}")
        return 1
    print(f"spec.md 齐备（{len(spec_files())} 份）")
    return 0


def cmd_status(as_json: bool = False) -> int:
    rows = []
    for path in spec_files():
        meta = read_meta(path)
        rows.append((show(path), meta))
    if as_json:
        import json

        print(json.dumps([{"path": str(p), **m} for p, m in rows], ensure_ascii=False, indent=2))
        return 0
    draft = sum(1 for _, m in rows if m["status"] != "stable")
    print(f"{'path':78} {'状态':7} {'规则':14} 确认人")
    for path, meta in rows:
        print(f"{path:78} {meta['status']:7} {','.join(meta['rules']):14} {meta['confirmed'] or '—'}")
    print(f"\n共 {len(rows)} 份：stable {len(rows) - draft} / draft {draft}")
    return 0


def cmd_confirm(targets: list[str], by: str) -> int:
    if not by.startswith("human:"):
        print("拒绝：确认人必须是 human:<标识>。agent 不能确认自己起草的宪法。", file=sys.stderr)
        return 2
    if not targets:
        print("用法：spec.py --confirm <路径> [<路径> ...] --by human:<标识>", file=sys.stderr)
        return 2
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    failed = 0
    for raw in targets:
        path = Path(raw)
        if not path.is_absolute():
            path = (REPO / raw).resolve()
        if not path.is_file() or path.name != "spec.md":
            print(f"跳过（不是 spec.md）：{raw}", file=sys.stderr)
            failed += 1
            continue
        text = path.read_text(encoding="utf-8")
        head, sep, body = text.partition("\n---")
        head = STATUS_LINE.sub("status: stable", head, count=1)
        head = CONFIRMED_BLOCK.sub("", head)
        if "confirmed:" not in head:
            head = head.rstrip("\n") + f"\nconfirmed:\n  by: {by}\n  at: {stamp}"
        path.write_text(head + sep + body, encoding="utf-8")
        print(f"已确认 {show(path)}")
    return int(bool(failed))


def scaffold(folder: Path, bundle: Path | None = None, by: str = "workbuddy/agent") -> Path | None:
    """为单个目录补 spec 骨架。已存在、缺上级、上级在库外时返回 None。

    bundle 显式传入，供 wiki.py 的 ingest 在 --bundle 指向副本时复用。
    """
    root = (bundle or BUNDLE).resolve()
    folder = folder.resolve()
    target = folder / "spec.md"
    if target.exists():
        return None
    parent = None
    for candidate in folder.parents:
        if (candidate / "spec.md").is_file():
            parent = candidate / "spec.md"
            break
    if parent is None or not parent.resolve().is_relative_to(root):
        return None
    import os

    target.write_text(
        SKELETON.format(
            title=f"{folder.name} · 本层规则",
            extends=os.path.relpath(parent, folder).replace("\\", "/"),
            parent=parent.stem,
            by=by,
            stamp=datetime.now().astimezone().isoformat(timespec="seconds"),
        ),
        encoding="utf-8",
    )
    return target


def cmd_scaffold(folders: list[str], by: str) -> int:
    made = 0
    for raw in folders:
        folder = (REPO / raw).resolve() if not Path(raw).is_absolute() else Path(raw)
        if not folder.is_dir():
            print(f"跳过（目录不存在）：{raw}", file=sys.stderr)
            continue
        target = scaffold(folder, BUNDLE, by)
        if target is None:
            print(f"跳过（已存在或缺可继承的上级）：{show(folder / 'spec.md')}", file=sys.stderr)
            continue
        print(f"+ {show(target)}（TODO 待填）")
        made += 1
    print(f"生成 {made} 份骨架")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="只报告缺失的 spec.md")
    group.add_argument("--status", action="store_true", help="列出每份 spec 的状态与确认人")
    group.add_argument("--confirm", nargs="+", metavar="PATH", help="标记为已确认（status: stable）")
    group.add_argument("--scaffold", nargs="+", metavar="DIR", help="为缺少 spec 的目录生成骨架")
    parser.add_argument("--by", default="human:owner", help="确认人或起草者标识")
    parser.add_argument("--json", action="store_true", help="与 --status 配合，输出 JSON")
    args = parser.parse_args()

    if args.check:
        return cmd_check()
    if args.status or not any((args.confirm, args.scaffold)):
        return cmd_status(args.json)
    if args.confirm:
        return cmd_confirm(args.confirm, args.by)
    return cmd_scaffold(args.scaffold, args.by)


if __name__ == "__main__":
    raise SystemExit(main())
