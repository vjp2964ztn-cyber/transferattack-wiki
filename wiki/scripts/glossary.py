#!/usr/bin/env python3
"""登记术语到术语表，并检查表结构与重复条目。

术语的判断留给人或 agent：本脚本只负责查重、插行、更新时间戳和记日志。
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml

from wiki import add_log_entry, replace_files, write_lock
from wiki_check import entity_errors, validator
from wiki_format import BUNDLE, SCHEMA, load_config, read_document


TERM_HEADER = "| 术语 |"
SEPARATOR = re.compile(r"\|[\s:|-]+\|")


def target_path(bundle: Path, scope: str, catalog: dict) -> Path:
    parts = Path(scope).parts
    if len(parts) == 1:
        if parts[0] not in catalog["domains"]:
            raise ValueError(f"未注册的领域: {scope!r}，见 wiki/schema/catalog.yaml")
    elif len(parts) == 2:
        directions = (catalog["domains"].get(parts[0]) or {}).get("directions", {})
        if parts[1] not in directions:
            raise ValueError(f"未注册的方向: {scope!r}，见 wiki/schema/catalog.yaml")
    else:
        raise ValueError(f"作用域须为「领域」或「领域/方向」: {scope!r}")
    path = bundle / scope / "glossary.md"
    if not path.is_file():
        raise ValueError(f"缺少术语表: {path.relative_to(bundle)}")
    return path


def table_span(lines: list[str]) -> tuple[int, int]:
    start = next((index for index, line in enumerate(lines) if line.startswith(TERM_HEADER)), None)
    if start is None:
        raise ValueError("未找到以「| 术语 |」开头的表格")
    if start + 1 >= len(lines) or not SEPARATOR.fullmatch(lines[start + 1].strip()):
        raise ValueError(f"第 {start + 2} 行应为表格分隔行")
    end = start + 2
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    return start, end


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def stamp(text: str, moment: str) -> str:
    """只改 generated 段里的 at:，其余 frontmatter 保持原样，避免整页重排。"""
    block = re.search(r"^generated:\n((?:[ \t]+.*\n?)+)", text, re.M)
    if not block:
        raise ValueError("frontmatter 缺少 generated 段")
    body = block[1]
    updated = re.sub(r"(^[ \t]+at:[ \t]*)\S+", lambda m: m[1] + moment, body, count=1, flags=re.M)
    if updated == body:
        updated = body if body.endswith("\n") else body + "\n"
        updated += f"  at: {moment}\n"
    return text[: block.start(1)] + updated + text[block.end(1) :]


def check(path: Path) -> list[str]:
    page = read_document(path)
    lines = page.body.splitlines()
    try:
        start, end = table_span(lines)
    except ValueError as exc:
        return [str(exc)]
    width = len(cells(lines[start]))
    problems = []
    seen: dict[str, int] = {}
    for index in range(start + 2, end):
        row = cells(lines[index])
        if len(row) != width:
            problems.append(f"第 {index + 1} 行 {len(row)} 列，表头 {width} 列")
            continue
        key = row[0].casefold()
        if not row[0]:
            problems.append(f"第 {index + 1} 行术语列为空")
        elif key in seen:
            problems.append(f"第 {index + 1} 行与第 {seen[key] + 1} 行重复：「{row[0]}」")
        else:
            seen[key] = index
    return problems


def uncovered(path: Path) -> list[str]:
    """本方向已归档、但未出现在本表「出处」列里的论文。

    比时间戳可靠：复制、clone、编辑器保存都会改 mtime，看不出术语有没有跟上论文。
    """
    papers = path.parent / "papers"
    if not papers.is_dir():
        return []
    cited = set(re.findall(r"papers/([A-Za-z0-9-]+)/", path.read_text(encoding="utf-8")))
    archived = sorted(
        folder.name for folder in papers.iterdir()
        if folder.is_dir() and (folder / "paper.pdf").is_file()
    )
    return [slug for slug in archived if slug not in cited]


def append(args, bundle: Path, catalog: dict) -> int:
    path = target_path(bundle, args.scope, catalog)
    page = read_document(path)
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    start, end = table_span(lines)
    header = cells(lines[start])
    if len(header) != 4:
        raise ValueError(f"{path.name} 有 {len(header)} 列，命令只处理四列表：{header}")
    for value in (args.term, args.canonical, args.avoid or "", args.note or ""):
        if "|" in value:
            raise ValueError(f"字段不能含竖线：{value!r}")
    for index in range(start + 2, end):
        if cells(lines[index])[0].casefold() == args.term.casefold():
            raise ValueError(
                f"「{args.term}」已在表中（第 {index + 1} 行）。要改措辞请直接编辑该行；"
                "要合并两个叫法，先删掉多余的再补。"
            )
    note = (args.note or "").strip()
    if re.fullmatch(r"(?:[A-Za-z0-9_./-]*/)?papers/[A-Za-z0-9-]+/index\.md", note):
        note = f"[原文]({note})"
    lines.insert(end, f"| {args.term} | {args.canonical} | {args.avoid or '—'} | {note or '—'} |")
    moment = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    updated = "\n".join(lines) + ("\n" if text.endswith("\n") else "")
    updated = stamp(updated, moment)
    original = path.read_text(encoding="utf-8")
    title = (page.meta or {}).get("title", path.stem)
    log, log_text = add_log_entry(bundle, path, f"{title} · {args.term}", False, action="登记术语", by=args.by)
    original_log = log.read_text(encoding="utf-8")
    replace_files({path: updated, log: log_text})
    errors = list(entity_errors(read_document(path), validator(SCHEMA / "entities.yaml")))
    if errors:
        replace_files({path: original, log: original_log})
        raise ValueError("术语表校验失败，已回滚：" + "；".join(errors))
    print(f"已登记「{args.term}」→ {path.relative_to(bundle)}（第 {end + 1} 行）")
    if (page.meta or {}).get("status") == "stable":
        print(f"注意：{path.name} 原为 stable，本次新增条目未经人核。复核后决定是否继续标 stable。")
    return 0


def report(paths: list[Path], bundle: Path, strict: bool = False) -> int:
    errors = 0
    gaps = 0
    for path in paths:
        label = path.relative_to(bundle).as_posix()
        problems = check(path)
        missing = uncovered(path)
        errors += len(problems)
        gaps += bool(missing)
        for problem in problems:
            print(f"{label}: {problem}")
        if missing:
            print(f"{label}: 这些论文未出现在出处列——{'、'.join(missing)}")
        if not problems and not missing:
            print(f"{label}: 表结构正常")
    if gaps:
        print(f"共 {gaps} 份术语表未覆盖本方向全部论文。确认后补出处，或用 --strict 把这类情况计为失败。")
    return 1 if errors or (strict and gaps) else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, default=BUNDLE)
    commands = parser.add_subparsers(dest="command", required=True)
    adding = commands.add_parser("add", help="登记一个术语（追加到表尾）")
    adding.add_argument("scope", metavar="领域[/方向]")
    adding.add_argument("--term", required=True, help="术语本身，用于查重")
    adding.add_argument("--canonical", required=True, help="全库统一叫法")
    adding.add_argument("--avoid", help="不要写成哪些叫法")
    adding.add_argument("--note", help="第四列：方向表填写出处，领域表填写理由")
    adding.add_argument("--by", default="workbuddy/agent", help="记入 log 的操作者")
    checking = commands.add_parser("check", help="检查表结构、列数与重复条目")
    checking.add_argument("scope", nargs="?", metavar="领域[/方向]")
    checking.add_argument("--strict", action="store_true", help="有论文未出现在出处列时计为失败")
    args = parser.parse_args()
    bundle = args.bundle.resolve()
    catalog = load_config(SCHEMA / "catalog.yaml")
    try:
        if args.command == "check":
            paths = [target_path(bundle, args.scope, catalog)] if args.scope else sorted(bundle.rglob("glossary.md"))
            return report(paths, bundle, args.strict)
        with write_lock(bundle):
            return append(args, bundle, catalog)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
