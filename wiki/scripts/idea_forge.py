"""创意层的不变量检查与候选材料汇总。

check 只查能从字面判定的东西：来路是否为空、判定标准有没有两档失败形态、成本四件套
是否齐全、查新有没有记录、空白主张能否指到位置。判断本身对不对，脚本管不了，也不该管。

scan 把生成候选要读的材料拼成一份，省得逐页翻。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from wiki_format import BUNDLE, Document, documents

DEAD_ENDS = BUNDLE.parent / "skills/idea-forge/references/dead-ends.md"
NOVELTY_VERDICTS = ("PROCEED", "PROCEED WITH CAUTION", "ABANDON", "未查新")
DIGEST_TODO = "待核"
ROUND_LIMIT = 15

# 「这里没人做过」是候选里最容易被感觉冒充的一句。查它有没有指向具体位置：
# 链接、表号、图号、节号、页码、论文标识都算位置；只有形容词不算。
BLANK_CLAIMS = re.compile(
    r"没人(?:做|测|试|问|验证)过|无人(?:做|测|试)|未曾(?:研究|验证)"
    r"|尚未(?:研究|验证|报道)|未见(?:报道|研究)|仍是空白|是个空白"
)
LOCATORS = re.compile(
    r"\]\(|表\s*\d|Table\s*\d|图\s*\d|Fig(?:ure)?\.?\s*\d|§\s*\d|第\s*\d+\s*页"
    r"|arXiv|doi|10\.\d{4}",
    re.I,
)
# 门 2 要求成本四件套齐全，四项都是能在段里找词的。
COST_ITEMS = {
    "BP 数": re.compile(r"\d+(?:\.\d+)?\s*[×x]\s*10|\d+\s*BP|BP\s*[=＝]"),
    "图数": re.compile(r"图数|张图|\d+\s*[×x]\s*\d+\s*图"),
    "折合标准实验": re.compile(r"标准实验"),
    "墙钟": re.compile(r"小时|分钟|墙钟"),
}


def paragraphs(text: str) -> list[str]:
    return [block.strip() for block in re.split(r"\n\s*\n", text) if block.strip()]


def blank_warnings(body: str, names: tuple[str, ...], where: str) -> list[str]:
    warnings: list[str] = []
    for name in names:
        block = section(body, name)
        if not block:
            continue
        for para in paragraphs(block):
            claim = BLANK_CLAIMS.search(para)
            if not claim or LOCATORS.search(para):
                continue
            head = re.sub(r"\s+", " ", para)[:48]
            warnings.append(
                f"「{name}」段有空白主张「{claim.group(0)}」但无可指位置（{head}…），确认能否指到表/图/节/论文"
            )
    return warnings


def thought_roots(bundle: Path) -> list[Path]:
    return sorted({path.parent for path in (bundle / "adversarial-examples").glob("thoughts")})


def section(body: str, name: str) -> str | None:
    """取 ``## name`` 到下一个同级标题之间的正文。"""
    pattern = re.compile(rf"^##\s+{re.escape(name)}\s*$(.*?)(?=^##\s|\Z)", re.M | re.S)
    match = pattern.search(body)
    return match.group(1) if match else None


def sections(body: str) -> list[str]:
    return re.findall(r"^##\s+(.+?)\s*$", body, re.M)


def guess_by(path: Path) -> str:
    return path.as_posix()


def hypothesis_errors(page: Document, relative: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    body = page.body
    meta = page.meta or {}

    related = [str(item) for item in (meta.get("related") or [])]
    road = [item for item in related if "/thoughts/notes/" in item or "/thoughts/problems/" in item]
    if not road:
        errors.append("猜想缺少来路：related 里没有指向 notes/ 或 problems/ 的条目")

    judge = section(body, "判定标准")
    if judge is None:
        errors.append("缺少「判定标准」章节")
    else:
        if "不成立" not in judge:
            errors.append("「判定标准」缺失败形态：没写什么结果算不成立")
        if "测不出" not in judge and "无法判断" not in judge:
            errors.append("「判定标准」缺「测不出」档，任何结果都会被解释成支持")
        if not re.search(r"[≥≤<>]\s*\d", judge):
            warnings.append("判定标准里没找到「比较符 + 数字」的阈值，人工确认")

    status = section(body, "状态")
    if status is None:
        errors.append("缺少「状态」章节")
    else:
        line = next((row for row in status.splitlines() if "查新：" in row), None)
        if line is None:
            errors.append("「状态」段首缺查新记录（查新：PROCEED / PROCEED WITH CAUTION / ABANDON）")
        else:
            verdict = re.search(r"查新：\s*([A-Za-z ]+|未查新)", line)
            value = verdict.group(1).strip() if verdict else ""
            if value not in NOVELTY_VERDICTS:
                errors.append(f"查新判定「{value}」不在三档之内")
            elif value == "未查新":
                warnings.append("查新未做，本页只能停在 draft")
            if value == "ABANDON" and not re.search(r"arXiv|doi|10\.\d{4}", line, re.I):
                errors.append("ABANDON 必须点名一篇已发表论文（arXiv 编号或 DOI）")

    cost = section(body, "成本全景")
    if cost is None:
        errors.append("缺少「成本全景」章节（门 2 要求四件套齐全）")
    else:
        missing = [name for name, pattern in COST_ITEMS.items() if not pattern.search(cost)]
        if missing:
            errors.append(f"「成本全景」缺 {'/'.join(missing)}")

    warnings.extend(blank_warnings(body, ("猜想", "为什么可能是真的"), "猜想"))
    return errors, warnings


def note_errors(page: Document) -> tuple[list[str], list[str]]:
    headings = sections(page.body)
    errors = [] if any("推翻" in heading for heading in headings) else ["笔记缺少「什么会推翻它」章节"]
    return errors, blank_warnings(page.body, ("论断", "依据"), "笔记")


def problem_errors(page: Document) -> list[str]:
    return ["问题缺少「现象」章节"] if section(page.body, "现象") is None else []


def dead_end_errors() -> list[str]:
    if not DEAD_ENDS.exists():
        return [f"缺少排除记录：{DEAD_ENDS.name}"]
    text = DEAD_ENDS.read_text(encoding="utf-8")
    ids = re.findall(r"^\|\s*(D-\d+)\s*\|", text, re.M)
    errors: list[str] = []
    if len(ids) != len(set(ids)):
        errors.append("dead-ends 存在重复编号")
    numbers = sorted({int(item.split("-")[1]) for item in ids})
    if numbers and numbers != list(range(1, len(numbers) + 1)):
        errors.append(f"dead-ends 编号不连续：{numbers}")
    return errors


def dead_end_warnings() -> list[str]:
    """单日归档条数超过上限，说明镜头在凑数——也可能是建库首轮广扫，所以只提醒。"""
    if not DEAD_ENDS.exists():
        return []
    text = DEAD_ENDS.read_text(encoding="utf-8")
    counts: dict[str, int] = {}
    for row in text.splitlines():
        if not re.match(r"^\|\s*D-\d+", row):
            continue
        date = re.search(r"\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*$", row)
        if date:
            counts[date.group(1)] = counts.get(date.group(1), 0) + 1
    return [
        f"dead-ends 在 {date} 归档了 {count} 条，超过单轮 {ROUND_LIMIT} 条上限，确认是广扫还是凑数"
        for date, count in sorted(counts.items())
        if count > ROUND_LIMIT
    ]


def run_check(bundle: Path) -> int:
    pages = documents(bundle)
    total = 0
    warned = 0
    for path, page in sorted(pages.items()):
        kind = (page.meta or {}).get("type")
        relative = path.relative_to(bundle)
        errors: list[str] = []
        warnings: list[str] = []
        if kind == "Hypothesis":
            errors, warnings = hypothesis_errors(page, relative)
        elif kind == "Reflection" and "/notes/" in relative.as_posix():
            errors, warnings = note_errors(page)
        elif kind == "Problem":
            errors = problem_errors(page)
        for message in errors:
            total += 1
            print(f"ERROR {relative.as_posix()}: {message}")
        for message in warnings:
            warned += 1
            print(f"WARN  {relative.as_posix()}: {message}")
    for message in dead_end_errors():
        total += 1
        print(f"ERROR {DEAD_ENDS.name}: {message}")
    for message in dead_end_warnings():
        warned += 1
        print(f"WARN  {DEAD_ENDS.name}: {message}")
    print(f"\n创意层检查：{total} 个错误 · {warned} 个提醒（提醒不算通过，逐条看）")
    return 1 if total else 0


def scan(bundle: Path) -> int:
    pages = documents(bundle)
    digests = sorted(path for path in pages if path.name == "digest.md")
    notes = sorted(
        (path, page) for path, page in pages.items()
        if (page.meta or {}).get("type") == "Reflection" and "/notes/" in path.as_posix()
    )
    problems = sorted(
        (path, page) for path, page in pages.items()
        if (page.meta or {}).get("type") == "Problem"
    )

    print("# 候选材料\n")
    print(f"速览 {len(digests)} 篇 · 笔记 {len(notes)} 条 · 问题 {len(problems)} 条\n")

    print("## 1 各篇「待核」\n")
    for path in digests:
        body = pages[path].body
        block = section(body, DIGEST_TODO)
        label = path.parent.name
        print(f"### {label}")
        if not block or not block.strip():
            print("- （空）\n")
            continue
        for line in block.strip().splitlines():
            line = line.strip()
            if line:
                print(line)
        print()

    print("## 2 已有笔记")
    for path, page in notes:
        print(f"- {path.name} · {(page.meta or {}).get('title', '')}")
    print()

    print("## 3 已登记问题")
    for path, page in problems:
        status = (page.meta or {}).get("status", "?")
        print(f"- {path.name} · {status} · {(page.meta or {}).get('title', '')}")
    print()

    print("## 4 已排除（不得重提）")
    if DEAD_ENDS.exists():
        for row in DEAD_ENDS.read_text(encoding="utf-8").splitlines():
            if re.match(r"^\|\s*D-\d+", row):
                print(row)
    else:
        print("- （无排除记录）")
    print()

    print("## 5 评测口径小节")
    for path, page in pages.items():
        if path.name == "evaluation-protocol.md":
            for heading in sections(page.body):
                print(f"- {heading}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="检查猜想、笔记、问题的必填结构")
    sub.add_parser("scan", help="汇总生成候选所需的材料")
    args = parser.parse_args()
    if args.command == "check":
        return run_check(BUNDLE)
    return scan(BUNDLE)


if __name__ == "__main__":
    sys.exit(main())
