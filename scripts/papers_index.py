#!/usr/bin/env python3
"""按 frontmatter 刷新 /papers/ 的索引表，并按模板新建论文页。

方向表读 papers/directions.yaml，论文表扫 papers/<方向>/*.md 的 frontmatter。
刷新只改写 `<!-- auto:xxx -->` 与 `<!-- auto:xxx:end -->` 之间的内容，正文其余部分不动。

用法:
    python3 scripts/papers_index.py                      # 刷新索引
    python3 scripts/papers_index.py --check              # 只比对，不写；有差异返回 1
    python3 scripts/papers_index.py new gradient "标题"   # 按模板新建一页
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wiki_check import as_list, load_directions, parse_front_matter  # noqa: E402

BUNDLE = Path(__file__).resolve().parent.parent / "docs" / "wiki"
PAPERS = BUNDLE / "papers"
REGISTRY = PAPERS / "directions.yaml"
TEMPLATE = BUNDLE / "meta" / "templates" / "paper.md"
TZ = timezone(timedelta(hours=8))


def now_iso() -> str:
    return datetime.now(TZ).replace(microsecond=0).isoformat()


def method_label(slug: str) -> str:
    page = BUNDLE / "methods" / f"{slug}.md"
    if page.exists():
        meta, _ = parse_front_matter(page.read_text(encoding="utf-8-sig"))
        if meta and meta.get("title"):
            return str(meta["title"])
    return slug.upper()


def esc(text: str) -> str:
    return str(text).replace("|", "\\|")


def paper_year(meta: dict) -> str:
    """年份取 sources 的 last_modified；没有就退到 generated.at。文件名不再承担年份。"""
    for s in as_list(meta.get("sources")):
        if isinstance(s, dict) and s.get("last_modified"):
            m = re.match(r"^(\d{4})", str(s["last_modified"]))
            if m:
                return m.group(1)
    gen = meta.get("generated")
    if isinstance(gen, dict) and gen.get("at"):
        m = re.match(r"^(\d{4})", str(gen["at"]))
        if m:
            return m.group(1)
    return "—"


def collect(directions: list[dict]) -> dict[str, list[dict]]:
    bucket: dict[str, list[dict]] = {d["id"]: [] for d in directions}
    for path in sorted(PAPERS.glob("*/*.md")):
        if path.name == "index.md" or path.name.startswith("_"):
            continue
        meta, _ = parse_front_matter(path.read_text(encoding="utf-8-sig"))
        if not meta or meta.get("type") != "Paper":
            continue
        direction = path.parent.name
        bucket.setdefault(direction, []).append({
            "path": f"/papers/{direction}/{path.name}",
            "title": str(meta.get("title", path.stem)),
            "year": paper_year(meta),
            "coverage": str(meta.get("coverage", "—")),
            "desc": str(meta.get("description", "—")),
            "stem": path.stem,
        })
    for items in bucket.values():
        items.sort(key=lambda p: (-int(p["year"]) if p["year"].isdigit() else 0, p["stem"]))
    return bucket


def render_dirs(directions: list[dict], bucket: dict[str, list[dict]]) -> str:
    rows = ["| 方向 | 文件夹 | 篇数 | 问的问题 |", "|---|---|---|---|"]
    for d in directions:
        rows.append(
            f"| {d.get('title', d['id'])} | [`{d['id']}/`](/papers/{d['id']}/index.md) "
            f"| {len(bucket.get(d['id'], []))} | {esc(d.get('question', ''))} |"
        )
    return "\n".join(rows)


def render_dir_block(d: dict, items: list[dict]) -> str:
    parts = [
        f"**问的问题**：{d.get('question', '')}",
        "",
        f"**进**：{d.get('admit', '')}",
        "",
        f"**不进**：{d.get('reject', '')}",
        "",
        "| 论文 | 年份 | coverage | 一句话 |",
        "|---|---|---|---|",
    ]
    if items:
        for p in items:
            parts.append(
                f"| [{esc(p['title'])}]({p['path']}) | {p['year']} | {p['coverage']} | {esc(p['desc'])} |"
            )
    else:
        parts.append("| — | | | 暂无 |")

    methods = d.get("methods") or []
    if isinstance(methods, list) and methods:
        links = " · ".join(f"[{method_label(m)}](/methods/{m}.md)" for m in methods)
        parts += ["", f"**本方向对应的方法页**：{links}"]
    return "\n".join(parts)


def splice(text: str, key: str, block: str) -> str:
    begin, end = f"<!-- auto:{key} -->", f"<!-- auto:{key}:end -->"
    if begin not in text or end not in text:
        return text
    head, rest = text.split(begin, 1)
    _, tail = rest.split(end, 1)
    return f"{head}{begin}\n{block}\n{end}{tail}"


def template_sections() -> str:
    """取模板里从第一个二级标题开始的段落骨架；frontmatter 由脚本自己拼。"""
    lines = TEMPLATE.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        if line.startswith("## "):
            return "\n".join(lines[i:]).rstrip() + "\n"
    raise SystemExit(f"模板里找不到 `## ` 段落骨架：{TEMPLATE}")


def yaml_str(value: str) -> str:
    """只在真会破坏 YAML 的地方加引号，别把 URL 也套上引号。"""
    risky = (not value) or value[0] in "[{\"'&*!|>%@`#" or ": " in value or " #" in value
    return f'"{value}"' if risky else value


def slugify(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def cmd_new(args) -> int:
    directions = load_directions(BUNDLE)
    ids = [d["id"] for d in directions]
    if args.direction not in ids:
        print(f"未注册的方向：{args.direction}\n可选：{'、'.join(ids)}", file=sys.stderr)
        return 2
    slug = args.slug or slugify(args.title)
    if not slug:
        print("标题里没有可用的 ASCII 字符，请用 --slug 指定文件名（论文名的小写连字符形式）", file=sys.stderr)
        return 2
    path = PAPERS / args.direction / f"{slug}.md"
    if path.exists():
        print(f"已存在，不覆盖：{path.relative_to(BUNDLE.parent.parent).as_posix()}", file=sys.stderr)
        return 1

    at = now_iso()
    stale = (datetime.now(TZ) + timedelta(days=730)).replace(microsecond=0).isoformat()
    fm = [
        "---",
        "type: Paper",
        f"title: {yaml_str(args.title)}",
        f"description: {yaml_str(args.desc or '待补：一句话说清这篇的核心主张。')}",
    ]
    if args.url:
        fm.append(f"resource: {yaml_str(args.url)}")
    fm += [
        "tags: [paper]",
        "coverage: stub",
        "generated:",
        f"  by: {args.by}",
        f"  at: {at}",
        "status: draft",
        f"stale_after: {stale}",
    ]
    if args.url or args.author:
        fm += ["sources:", f"  - id: paper{args.year or ''}", f"    resource: {yaml_str(args.url or '待补')}",
               f"    title: {yaml_str(args.title)}"]
        if args.author:
            fm.append(f"    author: {yaml_str(args.author)}")
        if args.year:
            fm.append(f"    last_modified: {args.year}-01-01T00:00:00+00:00")
    fm += ["---"]

    path.write_text(
        "\n".join(fm) + f"\n\n# {args.title}\n\n" + template_sections(), encoding="utf-8"
    )
    print(f"已创建 {path.relative_to(BUNDLE.parent.parent).as_posix()}")
    print("下一步：填正文 → python3 scripts/papers_index.py → python3 scripts/wiki_check.py")
    return 0


def cmd_refresh(check: bool) -> int:
    if not REGISTRY.exists():
        print(f"找不到方向注册表: {REGISTRY}", file=sys.stderr)
        return 2

    directions = load_directions(BUNDLE)
    bucket = collect(directions)
    plan: list[tuple[Path, str]] = []

    master = PAPERS / "index.md"
    if master.exists():
        plan.append((master, splice(
            master.read_text(encoding="utf-8"), "dirs", render_dirs(directions, bucket)
        )))
    for d in directions:
        page = PAPERS / d["id"] / "index.md"
        if not page.exists():
            continue
        plan.append((page, splice(
            page.read_text(encoding="utf-8"), "dir", render_dir_block(d, bucket.get(d["id"], []))
        )))

    changed = [(p, t) for p, t in plan if t != p.read_text(encoding="utf-8")]
    if check:
        for p, _ in changed:
            print(f"需刷新: {p.relative_to(BUNDLE.parent.parent).as_posix()}")
        print(f"结论：{len(changed)} 个索引需要刷新" if changed else "结论：索引已是最新")
        return 1 if changed else 0

    for p, t in changed:
        p.write_text(t, encoding="utf-8")

    total = sum(len(v) for v in bucket.values())
    print(f"已刷新 {len(changed)} 个索引，论文 {total} 篇。")
    for d in directions:
        n = len(bucket.get(d["id"], []))
        if n:
            print(f"  {d['id']:<12}{n}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")
    ap.add_argument("--check", action="store_true", help="只比对，不写")

    p_new = sub.add_parser("new", help="按模板新建一页论文笔记")
    p_new.add_argument("direction")
    p_new.add_argument("title")
    p_new.add_argument("--slug", help="文件名（默认由标题生成）")
    p_new.add_argument("--desc", help="一句话主张")
    p_new.add_argument("--url", help="论文链接")
    p_new.add_argument("--author", help="作者")
    p_new.add_argument("--year", help="年份")
    p_new.add_argument("--by", default="human:owner", help="generated.by，默认 human:owner")

    args = ap.parse_args()
    if args.cmd == "new":
        return cmd_new(args)
    return cmd_refresh(args.check)


if __name__ == "__main__":
    raise SystemExit(main())
