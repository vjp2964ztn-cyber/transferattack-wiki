#!/usr/bin/env python3
"""登记术语到术语表，并检查表结构与重复条目。

术语的判断留给人或 agent：本脚本只负责查重、插行、更新时间戳和记日志。

每张术语表里有两类表，回答的问题不同，不许混：
「术语表」说一个概念该怎么写，「方法名与缩写」说一个方法叫什么。
判断依据是术语列：纯 ASCII（SID、SAFER、SI-NI-FGSM）属于后者，含中文的属于前者。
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


TERM_HEADER = re.compile(r"^\|\s*(?:术语|概念)\s*\|")
ABBREV_HEADER = re.compile(r"^\|\s*(?:缩写|名称)\s*\|")
ABBREV_SECTION = re.compile(r"^#{2,6}\s*(?:缩写|方法名)")
SEPARATOR = re.compile(r"\|[\s:|-]+\|")
AVOID_COLUMN = "不要写成"
ASCII_NAME = re.compile(r"[A-Za-z][A-Za-z0-9]*(?:[-/.+][A-Za-z0-9]+)*")
CJK_RUN = re.compile(r"[\u4e00-\u9fff]+")
PURE_CJK = re.compile(r"[\u4e00-\u9fff]+")
CJK_MIN = 3  # 两个汉字在中文里几乎没有边界，查了也只是噪音
ALLOW_FILE = "glossary-allow.yaml"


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


def table_at(lines: list[str], header: re.Pattern, begin: int = 0) -> tuple[int, int] | None:
    for index in range(begin, len(lines)):
        if not header.match(lines[index]):
            continue
        if index + 1 >= len(lines) or not SEPARATOR.fullmatch(lines[index + 1].strip()):
            raise ValueError(f"第 {index + 2} 行应为表格分隔行")
        end = index + 2
        while end < len(lines) and lines[end].startswith("|"):
            end += 1
        return index, end
    return None


def table_span(lines: list[str]) -> tuple[int, int]:
    span = table_at(lines, TERM_HEADER)
    if span is None:
        raise ValueError("未找到以「| 术语 |」或「| 概念 |」开头的表格")
    return span


def abbrev_span(lines: list[str]) -> tuple[int, int] | None:
    heading = next((index for index, line in enumerate(lines) if ABBREV_SECTION.match(line)), None)
    if heading is None:
        return None
    return table_at(lines, ABBREV_HEADER, heading + 1)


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


def head_token(value: str) -> str:
    """「简称"成功率"」→「成功率」，「raw image（指未经预处理的原始文件）」→「raw image」。"""
    text = re.split(r"[（(]", value, maxsplit=1)[0].strip()
    text = re.sub(r"^(?:简称|只写|仅写|写成|不写|不要写成|不要写)\s*", "", text)
    return text.strip().strip("「」\"'“”").strip()


def strip_groups(text: str) -> str:
    """去掉括号注释再拆分，否则括号里的逗号会把一句说明切成几个假词。"""
    return re.sub(r"[（(][^）)]*[）)]", "", text)


def splits(value: str) -> list[str]:
    cleaned = strip_groups(value)
    return [item.strip().strip("「」\"'“”") for item in re.split(r"[、，,；;]", cleaned) if item.strip()]


def has_cjk(text: str) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]", text))


def check(path: Path) -> list[str]:
    page = read_document(path)
    lines = page.body.splitlines()
    try:
        start, end = table_span(lines)
    except ValueError as exc:
        return [str(exc)]
    header = cells(lines[start])
    width = len(header)
    problems = []
    seen: dict[str, int] = {}
    rows: list[list[str]] = []
    for index in range(start + 2, end):
        row = cells(lines[index])
        if len(row) != width:
            problems.append(f"第 {index + 1} 行 {len(row)} 列，表头 {width} 列")
            continue
        rows.append(row)
        key = row[0].casefold()
        if not row[0]:
            problems.append(f"第 {index + 1} 行概念列为空")
        elif key in seen:
            problems.append(f"第 {index + 1} 行与第 {seen[key] + 1} 行重复：「{row[0]}」")
        else:
            seen[key] = index
        if width >= 4 and not row[1]:
            problems.append(f"第 {index + 1} 行首选列为空")
        if row[0] and ASCII_NAME.fullmatch(row[0]) and len(row[0]) >= 2:
            problems.append(
                f"第 {index + 1} 行「{row[0]}」是缩写或专名，应移到「方法名与缩写」节"
                f"（那里回答它叫什么，这里回答一个概念怎么写）"
            )

    if width == 5:
        problems.extend(conflicts(rows, start))
    problems.extend(abbrev_errors(lines))
    return problems


def abbrev_errors(lines: list[str]) -> list[str]:
    """「方法名与缩写」节：列数一致、缩写与全称都不为空、缩写不重复。"""
    heading = next((index for index, line in enumerate(lines) if ABBREV_SECTION.match(line)), None)
    if heading is None:
        return []
    try:
        span = table_at(lines, ABBREV_HEADER, heading + 1)
    except ValueError as exc:
        return [f"方法名表：{exc}"]
    if span is None:
        return [f"第 {heading + 1} 行「{lines[heading].strip()}」下面没有以「| 缩写 |」开头的表"]
    start, end = span
    width = len(cells(lines[start]))
    if width < 2:
        return [f"第 {start + 1} 行方法名表只有 {width} 列，至少要有缩写与全称"]
    problems = []
    seen: dict[str, int] = {}
    for index in range(start + 2, end):
        row = cells(lines[index])
        if len(row) != width:
            problems.append(f"第 {index + 1} 行 {len(row)} 列，表头 {width} 列")
            continue
        key = row[0].casefold()
        if not row[0]:
            problems.append(f"第 {index + 1} 行缩写列为空")
        elif key in seen:
            problems.append(f"第 {index + 1} 行与第 {seen[key] + 1} 行缩写重复：「{row[0]}」")
        else:
            seen[key] = index
        if not row[1]:
            problems.append(f"第 {index + 1} 行全称列为空")
    return problems


def conflicts(rows: list[list[str]], start: int) -> list[str]:
    """同一写法不能既是某行的首选、又出现在另一行的「不要写成」里。"""
    preferred: dict[str, str] = {}
    for row in rows:
        for value in (row[1], row[2]):
            for token in splits(value):
                if token and token != "—":
                    preferred[token.casefold()] = row[0]
    problems = []
    for offset, row in enumerate(rows):
        for token in splits(row[3]):
            if token == "—":
                continue
            owner = preferred.get(token.casefold())
            if owner and owner != row[0]:
                problems.append(
                    f"第 {start + 3 + offset} 行「{token}」被列为不要写成，但它是「{owner}」一行的首选或可用"
                )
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
    for value in (args.term, args.canonical, args.ok, args.avoid, args.memo, args.note):
        if value and "|" in value:
            raise ValueError(f"字段不能含竖线：{value!r}")

    if args.kind == "abbrev":
        if not args.canonical:
            raise ValueError("方法名表至少要给 --canonical 全称")
        for flag, value in (("--ok", args.ok), ("--avoid", args.avoid)):
            if value:
                raise ValueError(f"{flag} 只用于术语表；方法名表用 --memo 写行文约定")
        try:
            span = abbrev_span(lines)
        except ValueError as exc:
            raise ValueError(f"方法名表：{exc}") from None
        if span is None:
            raise ValueError(
                f"{path.name} 还没有「## 方法名与缩写」节。先加这个标题和 "
                f"`| 缩写 | 全称 | 备注 | 出处 |` 表头，再登记。"
            )
        start, end = span
        width = len(cells(lines[start]))
        if width < 2:
            raise ValueError(f"方法名表只有 {width} 列，至少要有缩写与全称")
        cells_row = [args.term, args.canonical]
        if width >= 3:
            cells_row.append(args.memo or "—")
        if width >= 4:
            cells_row.append(args.note or "—")
        cells_row += ["—"] * (width - len(cells_row))
        for index in range(start + 2, end):
            if cells(lines[index])[0].casefold() == args.term.casefold():
                raise ValueError(f"「{args.term}」已在方法名表里（第 {index + 1} 行）。要改就直接编辑该行。")
    else:
        start, end = table_span(lines)
        width = len(cells(lines[start]))
        if width not in (4, 5):
            raise ValueError(f"{path.name} 有 {width} 列，命令只处理四列（方向表）或五列（领域表）")
        if args.memo:
            raise ValueError("--memo 只用于方法名表；术语表用 --avoid 写不要写成")
        for index in range(start + 2, end):
            if cells(lines[index])[0].casefold() == args.term.casefold():
                raise ValueError(
                    f"「{args.term}」已在表中（第 {index + 1} 行）。要改措辞请直接编辑该行；"
                    "要合并两个叫法，先删掉多余的再补。"
                )
        note = (args.note or "").strip()
        if re.fullmatch(r"(?:[A-Za-z0-9_./-]*/)?papers/[A-Za-z0-9-]+/index\.md", note):
            note = f"[原文]({note})"
        if width == 5:
            cells_row = [args.term, args.canonical, args.ok or "—", args.avoid or "—", note or "—"]
        else:
            if args.ok:
                raise ValueError(f"{path.name} 是四列方向表，没有「可用」列；--ok 只能用于领域表")
            cells_row = [args.term, args.canonical, args.avoid or "—", note or "—"]

    lines.insert(end, "| " + " | ".join(cells_row) + " |")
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


def avoid_map(paths: list[Path]) -> dict[str, tuple[str, str, bool]]:
    """收集「不要写成」列里的写法，值为（首选，「表名」，是否中文）。

    只读列名为「不要写成」的那一列。方向表里另有「用法与易混写法」，那一列是提示不是禁令，
    混进来会把「梯度」「优化器」这类正常用词全判成错。
    """
    mapping: dict[str, tuple[str, str, bool]] = {}
    for path in paths:
        page = read_document(path)
        lines = page.body.splitlines()
        try:
            start, end = table_span(lines)
        except ValueError:
            continue
        header = cells(lines[start])
        if AVOID_COLUMN not in header:
            continue
        column = header.index(AVOID_COLUMN)
        for index in range(start + 2, end):
            row = cells(lines[index])
            if len(row) != len(header):
                continue
            for token in splits(row[column]):
                head = head_token(token)
                if not head or head == "—":
                    continue
                if has_cjk(head):
                    if len(head) < CJK_MIN:
                        continue
                    mapping.setdefault(head, (row[1], path.name, True))
                elif len(head) >= 3:
                    mapping.setdefault(head, (row[1], path.name, False))
    return mapping


def allowed_forms() -> dict[str, list[str]]:
    """中文禁用词的白名单：这些更长写法里出现该词不算错。

    中文没有词边界，不靠白名单的话「成功率」会把「迁移成功率」「白盒成功率」全判成错。
    """
    path = SCHEMA / ALLOW_FILE
    if not path.is_file():
        return {}
    data = load_config(path) or {}
    return {str(key): [str(item) for item in (value or [])] for key, value in data.items()}


def cjk_spots(line: str, token: str, allow: list[str]) -> list[int]:
    """返回 token 在行内的列号，跳过落在白名单更长写法里的那些。"""
    if not PURE_CJK.fullmatch(token):
        # 中西混排（「不 work」）没法靠汉字串定位，整句子串匹配即可：夹着拉丁字母已经够特异。
        return [1] if token.casefold() in line.casefold() else []
    spots = []
    for run in CJK_RUN.finditer(line):
        text = run.group()
        offset = text.find(token)
        while offset >= 0:
            covered = False
            for form in allow:
                if token not in form:
                    continue
                found = text.find(form)
                while found >= 0:
                    if found <= offset and offset + len(token) <= found + len(form):
                        covered = True
                        break
                    found = text.find(form, found + 1)
                if covered:
                    break
            if not covered:
                spots.append(run.start() + offset)
            offset = text.find(token, offset + 1)
    return spots


def lint(bundle: Path, paths: list[Path], limit: int, strict: bool) -> int:
    mapping = avoid_map(paths)
    allow = allowed_forms()
    if not mapping:
        print("「不要写成」列里没有可反查的词")
        return 0
    stale = sorted(token for token in allow if token not in mapping)
    for token in stale:
        print(f"WARN  {ALLOW_FILE}: 白名单里的「{token}」已不是禁用词，删掉这行")
    # spec.md 写的是"禁止什么"，里面必须出现被禁的说法，扫它只会自我命中。
    targets = sorted(
        path for path in bundle.rglob("*.md")
        if path.name != "spec.md"
        and (
            "/thoughts/" in path.as_posix()
            or (path.name == "digest.md" and "/papers/" in path.as_posix())
        )
    )
    errors = 0
    warns = 0
    shown = 0
    for path in targets:
        label = path.relative_to(bundle).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        begin = 0
        if lines and lines[0].strip() == "---":
            for index in range(1, len(lines)):
                if lines[index].strip() == "---":
                    begin = index + 1
                    break
        for number in range(begin, len(lines)):
            line = lines[number]
            for token, (preferred, source, is_cjk) in mapping.items():
                if is_cjk:
                    spots = cjk_spots(line, token, allow.get(token, []))
                    if not spots:
                        continue
                    warns += len(spots)
                    if shown < limit:
                        shown += 1
                        print(f"WARN  {label}:{number + 1}: 「{token}」→ {preferred}（{source}）· 中文，需人工确认")
                else:
                    pattern = re.compile(rf"(?<![A-Za-z]){re.escape(token)}(?:s|es)?(?![A-Za-z])", re.I)
                    if not pattern.search(line):
                        continue
                    errors += 1
                    if shown < limit:
                        shown += 1
                        print(f"ERROR {label}:{number + 1}: 「{token}」→ {preferred}（{source}）")
    print(
        f"\n英文 {errors} 处按「不要写成」写；中文 {warns} 处疑似（中文同义词无词边界，"
        f"靠白名单压误报，剩下的逐条看）。"
    )
    if warns and not strict:
        print("中文这一档只提醒不改退出码；--strict 会让它也算失败。")
    return 1 if errors or (strict and warns) else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, default=BUNDLE)
    commands = parser.add_subparsers(dest="command", required=True)
    adding = commands.add_parser("add", help="登记一个术语或方法名（追加到表尾）")
    adding.add_argument("scope", metavar="领域[/方向]")
    adding.add_argument("--term", required=True, help="术语或缩写本身，用于查重")
    adding.add_argument("--canonical", help="术语表填首选叫法，方法名表填全称")
    adding.add_argument("--kind", choices=("term", "abbrev"), default="term", help="term 进术语表，abbrev 进方法名表")
    adding.add_argument("--ok", help="可用但不首选的写法，仅领域表五列有这一列")
    adding.add_argument("--avoid", help="不要写成哪些叫法")
    adding.add_argument("--memo", help="方法名表的「备注」列，写行文约定")
    adding.add_argument("--note", help="术语表填依据或出处，方法名表填出处")
    adding.add_argument("--by", default="workbuddy/agent", help="记入 log 的操作者")
    checking = commands.add_parser("check", help="检查表结构、列数、重复条目与缩写错位")
    checking.add_argument("scope", nargs="?", metavar="领域[/方向]")
    checking.add_argument("--strict", action="store_true", help="有论文未出现在出处列时计为失败")
    linting = commands.add_parser("lint", help="反查 thoughts 与 digest 里用了「不要写成」的说法")
    linting.add_argument("scope", nargs="?", metavar="领域[/方向]")
    linting.add_argument("--limit", type=int, default=20, help="最多打印多少处")
    linting.add_argument("--strict", action="store_true", help="中文疑似也算失败")
    args = parser.parse_args()
    bundle = args.bundle.resolve()
    catalog = load_config(SCHEMA / "catalog.yaml")
    if args.command == "add" and not args.canonical:
        print("--canonical 必填：术语表填首选叫法，方法名表填全称", file=sys.stderr)
        return 1
    try:
        if args.command == "check":
            paths = [target_path(bundle, args.scope, catalog)] if args.scope else sorted(bundle.rglob("glossary.md"))
            return report(paths, bundle, args.strict)
        if args.command == "lint":
            paths = [target_path(bundle, args.scope, catalog)] if args.scope else sorted(bundle.rglob("glossary.md"))
            return lint(bundle, paths, args.limit, args.strict)
        with write_lock(bundle):
            return append(args, bundle, catalog)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
