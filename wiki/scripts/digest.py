#!/usr/bin/env python3
"""论文速览页：给 agent 先读的入口页。

速览是判断，脚本不替人下判断。它只负责三件机械事：
- scaffold：按 extraction.json 生成骨架，把章节、页码、图表数这些数得出来的部分填好
- check：找出还没填的槽位，免得空壳被下一个 agent 当结论引用
- prompt：输出填写速览的指令，把阅读纪律固定在脚本里而不是靠记忆
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

import yaml

from wiki import write_lock
from wiki_check import entity_errors, validator
from wiki_format import (
    BUNDLE,
    DIGEST_PAGE,
    PAPER_PDF,
    PAPER_SECTIONS,
    PDF_EXTRACTION,
    SCHEMA,
    document_text,
    read_document,
)

REQUIRED_SECTIONS = ("一句话", "设定", "方法", "结果", "局限", "待核")
EMPTY_CELL = re.compile(r"\|\s*\|")

PROMPT = """给 {folder} 写速览页 {digest}。

## 读的顺序

1. `abstract.md`：拿到作者自述的贡献。先记下，但别当成结论。
2. `method.md`：读机制，不停在名字上。凡「我们引入 X」都要找到 X 怎么算。
3. `experiment.md`：只取三样——设置表、主结果表、消融。其余略过。
4. 仍有疑问再翻 introduction 与 appendix。

## 六节的写法

标题必须逐字是下面六个：schema 按字面校验，改一个字就失败。

`## 一句话` 主张 + 条件 + 幅度。写成「在 <设定> 下，<方法> 比 <基线> 高 N 点」。不写「提出了一种新方法」——那没有可推翻的内容。

`## 设定` 表格：代理模型、评测模型、数据集、ε/步数/步长、基线、预算是否对齐。没报的写「未报告」，别猜。

`## 方法` 3 到 6 条，只写改变更新方向的机制，每条链到章节页。摘要里的形容词不进这一节。

`## 结果` 表格：声称 / 数值 / 定位 / 证据强度 / 可比性。「定位」要能点到表号或图号，不能只写「实验部分」。

`## 局限` 分两类：作者承认的、你读出来的。后者才是这一页的价值所在。

`## 待核` PDF 里确认不了的事：没报的种子数、缺失的消融、含糊的计算预算。

## 三条纪律

1. **区分三种东西**：作者声称写 `[作者]`，你的判断写 `[我的]`，确认不了的写 `[待核]`。混着写，下一个读者就分不清哪句能引用。
2. **数字必须带定位和可比性**：同一张表的两行未必同预算；不同论文的平均值未必同一组模型。
3. **不凭幅度断言显著**：单次结果、未报种子数、领先幅度小于方差，都要标出来。

## 完成后

删掉全部 TODO，把 frontmatter 的 `coverage` 由 `stub` 改成 `partial` 或 `full`。
`coverage: stub` 的页面按 R5.5 不能被当结论引用。
"""


def papers(bundle: Path) -> list[Path]:
    return sorted(
        path.parent for path in bundle.rglob(PAPER_PDF) if (path.parent / PDF_EXTRACTION).is_file()
    )


def target(raw: str, bundle: Path) -> Path:
    """接受绝对路径、bundle 相对路径或当前目录相对路径。"""
    path = Path(raw)
    if path.is_absolute():
        folder = path
    else:
        candidate = (bundle / raw).resolve()
        folder = candidate if candidate.exists() else (Path.cwd() / raw).resolve()
    if not (folder / PAPER_PDF).is_file():
        raise ValueError(f"不是论文目录（缺 paper.pdf）：{raw}")
    return folder


def manifest(folder: Path) -> dict:
    return json.loads((folder / PDF_EXTRACTION).read_text(encoding="utf-8"))


def chapter_meta(folder: Path, name: str) -> dict:
    path = folder / f"{name}.md"
    return (read_document(path).meta or {}) if path.is_file() else {}


def coverage_section(folder: Path, data: dict) -> str:
    """脚本唯一能写的实质内容：这篇论文有多少页、多少图、章节怎么分布。"""
    spans = data.get("sections") or {}
    pages = [value for span in spans.values() for value in (span["start"][0], span["end"][0])]
    assets = data.get("assets") or {}
    extent = f"第 {min(pages)}–{max(pages)} 页" if pages else "页范围未知"
    links = []
    for name in spans:
        start = spans[name]["start"][0]
        links.append(f"[{PAPER_SECTIONS.get(name, name)}]({name}.md)（第 {start} 页）")
    lines = [
        f"本文 {len(spans)} 节、{len(assets)} 张图表，覆盖 {extent}。",
        "",
        "章节页：" + "、".join(links) + "。",
    ]
    if assets:
        lines.append(f"图表：[assets/index.md](assets/index.md)（{len(assets)} 个文件）。")
    return "\n".join(lines)


def _yaml_scalar(value: str) -> str:
    """把任意标题安全地写成 YAML 标量；含冒号的论文标题不能直接拼接。

    safe_dump 对长标量会追加一行 '...'（YAML 文档结束符）。写进 frontmatter
    后，解析器把 '...' 当成文档边界，下一行 'description:' 就成了无文档起始的
    块映射，报 "expected '<document start>', but found '<block mapping start>'"。
    文档结束符在 frontmatter 里没有意义，取它之前的内容即可。
    """
    dumped = yaml.safe_dump(value, allow_unicode=True, default_flow_style=True)
    return dumped.split("\n...", 1)[0].strip()


def stub(title: str, by: str, stamp: str, review: str, coverage: str) -> str:
    safe_title = _yaml_scalar(title)
    safe_overview = _yaml_scalar(f"速览：{title}")
    safe_description = _yaml_scalar(f"{title} 的主张、设定、关键数字与可信边界。翻章节页之前先读这一页。")
    return f"""---
type: Digest
title: {safe_overview}
description: {safe_description}
status: draft
coverage: stub
paper_title: {safe_title}
generated:
  by: {by}
  at: {stamp}
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: {review}
---

# 速览：{title}

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

TODO 主张 + 条件 + 幅度。写成「在 <设定> 下，<方法> 比 <基线> 高 N 点」，不写「提出了一种新方法」。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | TODO | |
| 评测模型 | TODO | |
| 数据集 | TODO | |
| ε / 步数 / 步长 | TODO | |
| 基线 | TODO | |
| 计算预算是否对齐 | TODO | |

## 方法

TODO 3 到 6 条，只写改变更新方向的机制，每条链到章节页。

- TODO → [Method](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| TODO | | TODO | 单次 / 多种子 | 与谁同预算 |

## 局限

- `[作者]` TODO
- `[我的]` TODO

## 待核

- TODO

## 覆盖

{coverage}
"""


def scaffold(folder: Path, bundle: Path, by: str | None = None) -> Path | None:
    by = by or "workbuddy/agent"
    path = folder / DIGEST_PAGE
    if path.exists():
        return None
    data = manifest(folder)
    first = next(iter(data.get("sections") or {}), "abstract")
    title = str(chapter_meta(folder, first).get("paper_title") or folder.name)
    now = datetime.now().astimezone()
    body = stub(
        title,
        by,
        now.isoformat(timespec="seconds"),
        (now + timedelta(days=180)).date().isoformat() + "T00:00:00+08:00",
        coverage_section(folder, data),
    )
    path.write_text(body, encoding="utf-8")
    return path


def slots(path: Path) -> list[str]:
    text = read_document(path).body
    problems = []
    todos = [i for i, line in enumerate(text.splitlines(), 1) if "TODO" in line]
    if todos:
        shown = "、".join(str(i) for i in todos[:8])
        problems.append(f"{len(todos)} 处 TODO 未填（第 {shown} 行）")
    blanks = [
        i
        for i, line in enumerate(text.splitlines(), 1)
        if line.strip().startswith("|") and set(line.strip()) - set("|-: ") and EMPTY_CELL.search(line)
    ]
    if blanks:
        shown = "、".join(str(i) for i in blanks[:8])
        problems.append(f"{len(blanks)} 行有空单元格（第 {shown} 行）")
    return problems


def report(folders: list[Path], bundle: Path, strict: bool) -> int:
    empty = 0
    total = 0
    for folder in folders:
        path = folder / DIGEST_PAGE
        label = folder.relative_to(bundle).as_posix()
        total += 1
        if not path.is_file():
            print(f"{label}: 缺 {DIGEST_PAGE}（agent 找不到入口，只能从章节页读起）")
            empty += 1
            continue
        problems = slots(path)
        meta = read_document(path).meta or {}
        if problems:
            empty += 1
            for problem in problems:
                print(f"{label}: {problem}")
            continue
        errors = list(entity_errors(read_document(path), validator(SCHEMA / "entities.yaml")))
        if errors:
            empty += 1
            for message in errors:
                print(f"{label}: schema: {message}")
            continue
        if meta.get("coverage") == "stub":
            empty += 1
            print(f"{label}: 槽位已填但 coverage 仍是 stub——填完了就改成 partial 或 full")
            continue
        print(f"{label}: 已填（coverage: {meta.get('coverage', '?')}）")
    if empty:
        print(f"\n{total} 篇论文中 {empty} 篇速览不可用。用 --strict 把这种情况计为失败。")
    else:
        print(f"\n{total} 篇论文的速览均可用。")
    return 1 if strict and empty else 0


def command_scaffold(args, bundle: Path) -> int:
    made = 0
    for raw in args.paper:
        folder = target(raw, bundle)
        path = scaffold(folder, bundle, args.by)
        if path is None:
            print(f"跳过（已存在）：{path.relative_to(bundle).as_posix()}")
            continue
        print(f"+ {path.relative_to(bundle).as_posix()}（TODO 待填）")
        made += 1
    print(f"生成 {made} 份速览骨架")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--bundle", type=Path, default=BUNDLE)
    commands = parser.add_subparsers(dest="command", required=True)

    making = commands.add_parser("scaffold", help="为论文目录生成速览骨架")
    making.add_argument("paper", nargs="+", metavar="论文目录")
    making.add_argument("--by", default="workbuddy/agent", help="generated.by 的取值")

    checking = commands.add_parser("check", help="检查速览是否还有未填槽位")
    checking.add_argument("paper", nargs="*", metavar="论文目录")
    checking.add_argument("--strict", action="store_true", help="有不可用的速览时计为失败")

    prompting = commands.add_parser("prompt", help="输出填写速览的指令")
    prompting.add_argument("paper", metavar="论文目录")

    args = parser.parse_args()
    bundle = args.bundle.resolve()
    try:
        if args.command == "prompt":
            folder = target(args.paper, bundle)
            page = folder / DIGEST_PAGE
            label = page.relative_to(bundle).as_posix() if page.is_relative_to(bundle) else page.as_posix()
            print(PROMPT.format(folder=folder.name, digest=label))
            return 0
        if args.command == "scaffold":
            with write_lock(bundle):
                return command_scaffold(args, bundle)
        folders = [target(raw, bundle) for raw in args.paper] if args.paper else papers(bundle)
        return report(folders, bundle, args.strict)
    except (OSError, ValueError, json.JSONDecodeError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
