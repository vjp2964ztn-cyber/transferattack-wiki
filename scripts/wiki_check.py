#!/usr/bin/env python3
"""OKF v0.2 bundle 机械检查。

检查 frontmatter 合法性、Actor 与时间格式、来源与脚注归属、
链接与关联、问题台账一致性、覆盖率与信任等级分布。

用法:
    python3 scripts/wiki_check.py
    python3 scripts/wiki_check.py --json
    python3 scripts/wiki_check.py --root /path/to/TransferAttack

退出码: 有 error → 1，否则 0。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

RESERVED = {"index.md", "log.md"}
STATUSES = {"draft", "stable", "deprecated"}
COVERAGES = {"stub", "partial", "full"}
SEVERITIES = {"high", "medium", "low"}
PROBLEM_STATES = {"open", "confirmed", "fixed", "wontfix"}
PROBLEM_TYPES = {
    "P-CONFLICT", "P-UNSOURCED", "P-GAP", "P-STALE",
    "P-BROKEN", "P-AMBIG", "P-RISK",
}
KNOWN_TYPES = {
    "AttackMethod", "Model", "Paper", "Reflection", "Hypothesis",
    "Experiment", "Finding", "Problem", "Convention", "Glossary",
    "CodeMap", "Protocol", "Template",
}
METHOD_SECTIONS = [
    "一句话", "做法", "关键参数", "迁移性证据", "已知失效场景", "与相邻方法的差异",
]

LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)")
FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
FOOTNOTE_RE = re.compile(r"\[\^([^\]\s]+)\]")
ISO_TZ_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$"
)
ACTOR_RE = re.compile(r"^(?:human:\S+|process:\S+|[\w.-]+/[\w.-]+)$")
PAPER_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)+\.md$")
AUTHOR_YEAR_RE = re.compile(r"^[a-z]+-\d{4}(?:-|$)")


# ------------------------------------------------------------------ 论文方向注册表
def load_directions(bundle: Path) -> list[dict]:
    """解析 papers/directions.yaml。结构固定为 list-of-map，不引入完整 YAML 依赖。"""
    reg = bundle / "papers" / "directions.yaml"
    if not reg.is_file():
        return []
    out: list[dict] = []
    cur: dict | None = None
    for raw in reg.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^-\s+id:\s*(\S+)$", line)
        if m:
            cur = {"id": m.group(1)}
            out.append(cur)
            continue
        m = re.match(r"^\s{2,}(\w+):\s*(.*)$", line)
        if m and cur is not None:
            key, val = m.group(1), m.group(2).strip()
            if val.startswith("[") and val.endswith("]"):
                cur[key] = [x.strip() for x in val[1:-1].split(",") if x.strip()]
            else:
                cur[key] = val
    return out


# ------------------------------------------------------------------ YAML 子集
def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def _split_kv(text: str):
    """按第一个 ': ' 切分；以 ':' 结尾视为块起始。'arxiv:1710' 不算 kv。"""
    if ": " in text:
        k, v = text.split(": ", 1)
        if k.strip():
            return k.strip(), v.strip()
    if text.endswith(":"):
        return text[:-1].strip(), ""
    return None


def _scalar(text: str):
    t = text.strip()
    if t.startswith("[") and t.endswith("]"):
        inner = t[1:-1].strip()
        return [x.strip().strip("'\"") for x in inner.split(",") if x.strip()]
    if t.startswith("{") and t.endswith("}"):
        return _inline_map(t)
    if t in {"true", "false"}:
        return t == "true"
    if t in {"null", "~"}:
        return None
    return t.strip("'\"")


def _inline_map(text: str) -> dict:
    inner = text.strip()[1:-1]
    parts, buf, depth = [], "", 0
    for ch in inner:
        if ch in "{[(":
            depth += 1
        elif ch in "}])":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(buf)
            buf = ""
        else:
            buf += ch
    if buf.strip():
        parts.append(buf)
    out = {}
    for part in parts:
        kv = _split_kv(part.strip())
        if kv:
            out[kv[0]] = _scalar(kv[1]) if kv[1] else None
    return out


def _parse_block(lines: list[str], i: int, indent: int):
    if i < len(lines) and lines[i].lstrip().startswith("- "):
        return _parse_list(lines, i, indent)
    return _parse_map(lines, i, indent)


def _parse_map(lines: list[str], i: int, indent: int):
    out: dict = {}
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if _indent(line) < indent:
            break
        if _indent(line) > indent:
            i += 1
            continue
        if line.lstrip().startswith("- "):
            break
        kv = _split_kv(line.strip())
        i += 1
        if not kv:
            continue
        key, val = kv
        if val:
            out[key] = _scalar(val)
        else:
            if i < len(lines) and lines[i].strip() and _indent(lines[i]) > indent:
                out[key], i = _parse_block(lines, i, _indent(lines[i]))
            else:
                out[key] = []
    return out, i


def _parse_list(lines: list[str], i: int, indent: int):
    out: list = []
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if _indent(line) != indent or not line.lstrip().startswith("- "):
            break
        rest = line.lstrip()[2:].strip()
        i += 1
        kv = _split_kv(rest)
        if kv:
            item: dict = {}
            key, val = kv
            if val:
                item[key] = _scalar(val)
            else:
                item[key], i = _parse_block(lines, i, _indent(lines[i])) if (i < len(lines) and lines[i].strip() and _indent(lines[i]) > indent) else ([], i)
            while i < len(lines) and lines[i].strip() and _indent(lines[i]) > indent:
                nxt = _split_kv(lines[i].strip())
                if not nxt:
                    i += 1
                    continue
                k2, v2 = nxt
                i += 1
                if v2:
                    item[k2] = _scalar(v2)
                elif i < len(lines) and lines[i].strip() and _indent(lines[i]) > indent:
                    item[k2], i = _parse_block(lines, i, _indent(lines[i]))
                else:
                    item[k2] = []
            out.append(item)
        else:
            out.append(_scalar(rest))
    return out, i


def parse_front_matter(text: str) -> tuple[dict | None, str]:
    if not text.startswith("---"):
        return None, text
    lines = text.splitlines()
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None, text
    body_lines = [l for l in lines[1:end] if l.strip() and not l.lstrip().startswith("#")]
    meta, _ = _parse_map(body_lines, 0, 0)
    return meta, "\n".join(lines[end + 1:])


def strip_code(body: str) -> str:
    return INLINE_CODE_RE.sub("", FENCE_RE.sub("", body))


def as_list(value) -> list:
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def trust_tier(meta: dict) -> str:
    verified = as_list(meta.get("verified"))
    if not verified:
        return "unverified"
    actors = [v.get("by") for v in verified if isinstance(v, dict)]
    if any(isinstance(a, str) and a.startswith("human:") for a in actors):
        return "human-reviewed"
    if actors:
        return "machine-confirmed"
    return "unverified"


# ------------------------------------------------------------------ 检查
class Report:
    def __init__(self) -> None:
        self.errors: list[tuple[str, str, str]] = []
        self.warns: list[tuple[str, str, str]] = []

    def err(self, scope: str, code: str, msg: str) -> None:
        self.errors.append((scope, code, msg))

    def warn(self, scope: str, code: str, msg: str) -> None:
        self.warns.append((scope, code, msg))


def rel(path: Path, base: Path) -> str:
    return path.relative_to(base).as_posix()


def run(root: Path, bundle: Path) -> tuple[Report, dict]:
    rep = Report()
    concepts: dict[str, dict] = {}
    bodies: dict[str, str] = {}
    paths: dict[str, Path] = {}
    reserved: set[str] = set()

    directions = load_directions(bundle)
    dir_ids = [str(d["id"]) for d in directions if d.get("id")]
    for did in dir_ids:
        if not (bundle / "papers" / did / "index.md").is_file():
            rep.err(f"papers/{did}", "E21", "注册方向缺目录或 index.md")

    for path in sorted(bundle.rglob("*.md")):
        text = path.read_text(encoding="utf-8-sig")
        cid = rel(path, bundle)[:-3]
        meta, body = parse_front_matter(text)

        if path.name in RESERVED:
            reserved.add(cid)
            if meta is not None and "type" in meta:
                rep.err(cid, "E1", "index.md / log.md 是保留文件名，不得带 type")
            continue

        if path.name.startswith("_"):
            continue          # 以 _ 开头的是草稿/私有页，不参与校验与索引

        if meta is None:
            rep.err(cid, "E2", "缺少 frontmatter")
            meta = {}

        concepts[cid] = meta
        bodies[cid] = body
        paths[cid] = path

        if "type" not in meta:
            rep.err(cid, "E3", "缺少必填字段 type")
        elif meta["type"] not in KNOWN_TYPES:
            rep.warn(cid, "W1", f"type `{meta['type']}` 不在本库词表内（规范允许，但建议登记）")

        status = meta.get("status")
        if status is not None and status not in STATUSES:
            rep.err(cid, "E4", f"status 非法：`{status}`")

        cov = meta.get("coverage")
        if cov is not None and cov not in COVERAGES:
            rep.err(cid, "E5", f"coverage 非法：`{cov}`")

        gen = meta.get("generated")
        if not isinstance(gen, dict):
            rep.err(cid, "E6", "缺少 generated（含 by 与 at）")
        else:
            by, at = gen.get("by"), gen.get("at")
            if not by:
                rep.err(cid, "E6", "generated.by 缺失")
            elif not ACTOR_RE.match(str(by)):
                rep.err(cid, "E7", f"Actor 格式非法：`{by}`（应 human:x / name/model / process:x）")
            if not at:
                rep.err(cid, "E6", "generated.at 缺失")
            elif not ISO_TZ_RE.match(str(at)):
                rep.err(cid, "E8", f"generated.at 需 ISO8601 带时区：`{at}`")

        for v in as_list(meta.get("verified")):
            if not isinstance(v, dict):
                rep.err(cid, "E9", "verified 条目应为 { by, at } 映射")
                continue
            if not ACTOR_RE.match(str(v.get("by", ""))):
                rep.err(cid, "E7", f"verified.by 格式非法：`{v.get('by')}`")
            if not ISO_TZ_RE.match(str(v.get("at", ""))):
                rep.err(cid, "E8", f"verified.at 需 ISO8601 带时区：`{v.get('at')}`")

        stale = meta.get("stale_after")
        if stale:
            if not ISO_TZ_RE.match(str(stale)):
                rep.err(cid, "E8", f"stale_after 需 ISO8601 带时区：`{stale}`")
            else:
                try:
                    due = datetime.fromisoformat(str(stale).replace("Z", "+00:00"))
                    if due < datetime.now(timezone.utc):
                        rep.warn(cid, "W2", f"已过 stale_after（{stale}），需重新确认")
                except ValueError:
                    rep.err(cid, "E8", f"stale_after 无法解析：`{stale}`")

        source_ids = set()
        for s in as_list(meta.get("sources")):
            if not isinstance(s, dict):
                rep.err(cid, "E10", "sources 条目应为映射")
                continue
            if not s.get("resource"):
                rep.err(cid, "E10", "sources 条目缺少必填项 resource")
            if s.get("id"):
                source_ids.add(str(s["id"]))

        clean = strip_code(bodies[cid])
        for fid in FOOTNOTE_RE.findall(FENCE_RE.sub("", bodies[cid])):
            if fid not in source_ids:
                rep.err(cid, "E11", f"脚注 [^{fid}] 没有对应的 sources[].id")

        for ref in as_list(meta.get("relates_to")):
            target = bundle / str(ref).lstrip("/")
            if not target.exists():
                rep.err(cid, "E12", f"relates_to 指向不存在的文件：`{ref}`")

        for _, href in LINK_RE.findall(clean):
            href = href.split("#")[0].strip()
            if not href or href.startswith(("http://", "https://", "mailto:")):
                continue
            target = (bundle / href.lstrip("/")) if href.startswith("/") else (path.parent / href)
            if not target.exists():
                rep.err(cid, "E13", f"断链：{href}")

        res = meta.get("resource")
        if isinstance(res, str) and res.startswith("repo://") and (root / "transferattack").is_dir():
            if not (root / res[len("repo://"):]).exists():
                rep.err(cid, "E14", f"resource 指向不存在的仓库路径：{res}")

        if meta.get("type") == "AttackMethod" and cov in {"partial", "full"}:
            missing = [s for s in METHOD_SECTIONS if f"## {s}" not in bodies[cid]]
            if missing:
                rep.warn(cid, "W3", f"coverage={cov} 但缺段：{'、'.join(missing)}")

        if meta.get("type") == "Problem":
            m = re.match(r"problems/P-(\d{4})", cid)
            if not m:
                rep.err(cid, "E15", "问题页路径应为 problems/P-xxxx-<slug>.md")
            if meta.get("problem_type") not in PROBLEM_TYPES:
                rep.err(cid, "E16", f"problem_type 非法：`{meta.get('problem_type')}`")
            if meta.get("problem_state") not in PROBLEM_STATES:
                rep.err(cid, "E16", f"problem_state 非法：`{meta.get('problem_state')}`")
            if meta.get("severity") not in SEVERITIES:
                rep.err(cid, "E16", f"severity 非法：`{meta.get('severity')}`")
            if meta.get("problem_state") == "fixed" and not meta.get("resolution"):
                rep.err(cid, "E17", "problem_state=fixed 但缺少 resolution")

        if meta.get("type") == "Paper":
            parts = cid.split("/")
            if len(parts) < 3 or parts[0] != "papers":
                rep.err(cid, "E20", "论文页必须放在 papers/<方向>/ 下，不能直接躺在 papers/ 根")
            elif dir_ids and parts[1] not in dir_ids:
                rep.err(cid, "E20", f"方向 `{parts[1]}` 未在 papers/directions.yaml 注册")
            for key in ("also_relevant_to", "direction", "directions"):
                if key in meta:
                    rep.err(cid, "E22", f"论文页不写方向字段（`{key}`），方向由所在目录唯一决定")
            if not PAPER_NAME_RE.match(path.name):
                rep.warn(cid, "W7", f"文件名应是论文名（小写连字符，≥2 段），当前 `{path.name}`")
            elif AUTHOR_YEAR_RE.match(path.name):
                rep.warn(cid, "W7", f"文件名是「作者-年份」而不是论文名：`{path.name}`")

    # 保留页（index / log）是导航枢纽，链接同样要检。
    # 不检的话，方向表指向一个不存在的页面也没人发现——而那正是 agent 的入口。
    for cid in sorted(reserved):
        path = bundle / f"{cid}.md"
        for _, href in LINK_RE.findall(strip_code(path.read_text(encoding="utf-8-sig"))):
            href = href.split("#")[0].strip()
            if not href or href.startswith(("http://", "https://", "mailto:")):
                continue
            target = (bundle / href.lstrip("/")) if href.startswith("/") else (path.parent / href)
            if not target.exists():
                rep.err(cid, "E19", f"断链：{href}")

    # 编号唯一
    seen: dict[str, str] = {}
    for cid, meta in concepts.items():
        if meta.get("type") != "Problem":
            continue
        m = re.match(r"problems/P-(\d{4})", cid)
        if m:
            if m.group(1) in seen:
                rep.err(cid, "E18", f"编号 P-{m.group(1)} 与 {seen[m.group(1)]} 重复")
            seen[m.group(1)] = cid

    # 孤儿页
    referenced: set[str] = set()
    for cid in list(concepts) + list(reserved):
        src = paths.get(cid) or (bundle / f"{cid}.md")
        body = bodies.get(cid, src.read_text(encoding="utf-8-sig"))
        for _, href in LINK_RE.findall(strip_code(body)):
            href = href.split("#")[0].strip()
            if not href or href.startswith(("http://", "https://", "mailto:")):
                continue
            target = (bundle / href.lstrip("/")) if href.startswith("/") else (src.parent / href)
            try:
                referenced.add(rel(target.resolve(), bundle.resolve())[:-3])
            except ValueError:
                pass
        for ref in as_list(concepts.get(cid, {}).get("relates_to")):
            referenced.add(str(ref).lstrip("/")[:-3])
    for cid in concepts:
        if cid not in referenced:
            rep.warn(cid, "W4", "孤儿页：没有页面链接到它")

    # 统计
    by_type: dict[str, int] = {}
    tiers = {"unverified": 0, "machine-confirmed": 0, "human-reviewed": 0}
    expired = 0
    for cid, meta in concepts.items():
        t = str(meta.get("type", "?"))
        by_type[t] = by_type.get(t, 0) + 1
        tiers[trust_tier(meta)] += 1
        if meta.get("stale_after"):
            try:
                if datetime.fromisoformat(str(meta["stale_after"]).replace("Z", "+00:00")) < datetime.now(timezone.utc):
                    expired += 1
            except ValueError:
                pass

    methods = [m for m in concepts.values() if m.get("type") == "AttackMethod"]
    cov_count = {c: sum(1 for m in methods if m.get("coverage") == c) for c in COVERAGES}
    if methods and cov_count["stub"] / len(methods) > 0.5:
        rep.warn("methods", "W5", f"stub 占比 {cov_count['stub']}/{len(methods)} 超过 50%，检索会大面积落空")

    papers_by_dir: dict[str, int] = {}
    for cid, m in concepts.items():
        if m.get("type") == "Paper":
            parts = cid.split("/")
            key = parts[1] if len(parts) > 1 else "?"
            papers_by_dir[key] = papers_by_dir.get(key, 0) + 1

    open_problems = [
        (cid, m.get("severity"))
        for cid, m in concepts.items()
        if m.get("type") == "Problem" and m.get("problem_state") in {"open", "confirmed"}
    ]
    hypotheses_open = sum(
        1 for m in concepts.values()
        if m.get("type") == "Hypothesis" and m.get("status") != "deprecated"
    )

    stats = {
        "concepts": len(concepts),
        "reserved": len(reserved),
        "by_type": dict(sorted(by_type.items())),
        "method_coverage": cov_count,
        "trust_tiers": tiers,
        "stale": expired,
        "open_problems": len(open_problems),
        "open_by_severity": {
            s: sum(1 for _, sev in open_problems if sev == s) for s in ("high", "medium", "low")
        },
        "open_hypotheses": hypotheses_open,
        "papers_by_direction": dict(sorted(papers_by_dir.items())),
        "errors": len(rep.errors),
        "warnings": len(rep.warns),
    }
    return rep, stats


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", help="仓库根目录，默认本脚本上级目录")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parent.parent
    bundle = root / "docs" / "wiki"
    if not bundle.is_dir():
        print(f"找不到 bundle: {bundle}", file=sys.stderr)
        return 2

    rep, stats = run(root, bundle)

    if args.json:
        print(json.dumps({
            "stats": stats,
            "errors": [{"page": s, "code": c, "message": m} for s, c, m in rep.errors],
            "warnings": [{"page": s, "code": c, "message": m} for s, c, m in rep.warns],
        }, ensure_ascii=False, indent=2))
        return 1 if rep.errors else 0

    print("=" * 64)
    print("OKF v0.2 bundle 检查  ·  docs/wiki")
    print("=" * 64)
    print(f"概念文档      {stats['concepts']}  (另 {stats['reserved']} 个保留文件)")
    for t, n in stats["by_type"].items():
        print(f"  {t:<14}{n}")
    mc = stats["method_coverage"]
    print(f"方法覆盖      full {mc['full']} / partial {mc['partial']} / stub {mc['stub']}")
    pd = stats["papers_by_direction"]
    if pd:
        print("论文方向      " + " / ".join(f"{k} {v}" for k, v in pd.items()))
    tt = stats["trust_tiers"]
    print(f"信任等级      human {tt['human-reviewed']} / machine {tt['machine-confirmed']} / unverified {tt['unverified']}")
    print(f"过期待确认    {stats['stale']}")
    print(f"open 问题     {stats['open_problems']}  (high {stats['open_by_severity']['high']} / medium {stats['open_by_severity']['medium']} / low {stats['open_by_severity']['low']})")
    print(f"活跃假设      {stats['open_hypotheses']}")
    print()

    def dump(title: str, rows: list[tuple[str, str, str]]) -> None:
        if not rows:
            print(f"{title}：无")
            return
        print(f"{title} ({len(rows)})")
        grouped: dict[str, list[tuple[str, str, str]]] = {}
        for scope, code, msg in rows:
            grouped.setdefault(code, []).append((scope, code, msg))
        for code in sorted(grouped):
            items = grouped[code]
            print(f"  [{code}] {len(items)} 项")
            for scope, _, msg in items[:5]:
                print(f"    - {scope}: {msg}")
            if len(items) > 5:
                print(f"    ... 其余 {len(items) - 5} 项用 --json 查看")
        print()

    dump("错误", rep.errors)
    dump("告警", rep.warns)

    print("-" * 64)
    if rep.errors:
        print(f"结论：不通过（{len(rep.errors)} 错 / {len(rep.warns)} 警）")
        return 1
    print(f"结论：通过（{len(rep.warns)} 警）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
