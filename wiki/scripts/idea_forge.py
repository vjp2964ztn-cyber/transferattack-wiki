"""创意层的不变量检查与候选材料汇总。

check 只查能从字面判定的东西：来路是否为空、影响栏有没有指向、判定标准有没有两档失败
形态、成本四件套是否齐全、查新有没有记录、空白主张能否指到位置。判断本身对不对，脚本
管不了，也不该管。

scan 把生成候选要读的材料拼成一份，省得逐页翻。

matrix 单独输出跨篇设定矩阵。单篇速览只能给出它自己写进局限里的东西，跨篇并排才看得出
哪些维度所有篇取同一个值——那些才是没被探索的。
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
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
SETTINGS = "设定"
PLACEHOLDER = "—"
# 短值才适合逐项比；超过这个长度说明写成了句子，只能人读。
SHORT_VALUE = 16
# 表格单元格的显示宽度，超过就截断。
CELL_WIDTH = 24
# 模板把四个量写进一行。拆开逐项比，才能看出哪个量是真的全同。
COMPOUND = {"ε / 步数 / 步长": ("ε", "步数 T", "步长 α", "衰减 μ")}
SPLIT_VALUE = re.compile(r"[、，,]\s*")
# 候选的影响栏要能指到具体做法，不是「有意义」「值得研究」。
IMPACT_ACTIONS = re.compile(r"改|不再|应当|应该|必须|会变|需重写|失效|不再成立|降到|升到")
# 指到具体对象：库内链接、论文路径。
IMPACT_LOCATOR = re.compile(r"\]\(|papers/")
# 方法缩写：两个以上连续大写字母。但 BP、ASR、GPU 这类是计量与硬件词——
# 写「BP 会降到 5」并没有指向任何人的做法，按方法名算会让影响栏白白过关。
NOT_METHODS = frozenset(
    {"BP", "ASR", "GPU", "CPU", "TPU", "FLOP", "FLOPS", "FPS", "OOM", "RAM", "VRAM"}
)
ACRONYM = re.compile(r"(?<![A-Za-z0-9])[A-Z][A-Z0-9]{1,}(?![A-Za-z0-9])")
# 成本表的内部算术：1 个标准实验 = 10⁴ BP；同一页各阶段 BP / 图数 应相同（那就是 T × N）。
STANDARD_BP = 10_000
COST_STANDARD_TOLERANCE = 0.02
COST_RATIO_TOLERANCE = 0.01
_SUPERSCRIPT = {
    "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4",
    "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9",
    "⁻": "-", "⁺": "+",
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
        errors.extend(cost_arithmetic_issues(cost))

    impact = section(body, "影响")
    if impact is None:
        errors.append("缺少「影响」章节：说不出会改谁的什么做法，就是复述已知结论")
    else:
        if not impact_points(impact):
            errors.append(
                "「影响」段没有指向任何具体方法或库内页面：点名一个方法缩写、一条链接，"
                "否则读者无法核对谁的做法会变"
            )
        elif not IMPACT_ACTIONS.search(impact):
            warnings.append("「影响」段有指向但没写会改什么（改/不再/应当/失效这类动作）")

    warnings.extend(blank_warnings(body, ("猜想", "为什么可能是真的", "影响"), "猜想"))
    return errors, warnings


def note_errors(page: Document) -> tuple[list[str], list[str]]:
    headings = sections(page.body)
    errors = [] if any("推翻" in heading for heading in headings) else ["笔记缺少「什么会推翻它」章节"]
    warnings = blank_warnings(page.body, ("论断", "依据"), "笔记")
    if section(page.body, "影响") is None:
        warnings.append("笔记没有「影响」章：候选落到 notes 也该说明会改谁的做法（不强制，纯档案页可缺）")
    return errors, warnings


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


def impact_points(text: str) -> list[str]:
    """「影响」段指向的具体对象：库内链接、论文路径、方法缩写。

    `[A-Z]{2,}` 会连 BP、ASR 一起命中，所以缩写要过一遍名单。
    """
    found = IMPACT_LOCATOR.findall(text)
    found.extend(token for token in ACRONYM.findall(text) if token not in NOT_METHODS)
    return found


def _expand_superscripts(text: str) -> str:
    """把 10⁵ / 10⁻³ 展开成 10^5 / 10^-3。

    不展开的话 NFKC 会把上标压成普通数字，2.4×10⁵ 会变成 2.4×105。
    """

    def repl(match: re.Match[str]) -> str:
        return "^" + "".join(_SUPERSCRIPT[ch] for ch in match.group(0))

    return re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+", repl, text)


def parse_scalar(text: str) -> float | None:
    """取单元格里的一个数：2.4×10⁵ / 10⁴ / 1.2e6 / 120。取不到返回 None。"""
    value = _expand_superscripts(text).replace(" ", "").replace("×", "x").replace("*", "x")
    match = re.search(r"(\d+(?:\.\d+)?)x10\^(-?\d+)", value)
    if match:
        return float(match.group(1)) * 10 ** int(match.group(2))
    match = re.search(r"(?<![\d.])10\^(-?\d+)", value)
    if match:
        return 10 ** int(match.group(1))
    match = re.search(r"(\d+(?:\.\d+)?)[eE]([+-]?\d+)", value)
    if match:
        return float(match.group(1)) * 10 ** int(match.group(2))
    match = re.search(r"(\d+(?:\.\d+)?)", value)
    return float(match.group(1)) if match else None


def parse_product(text: str) -> float | None:
    """图数列：`4 × 200` 算乘积，`1000` 就是它本身。"""
    value = _expand_superscripts(text).replace(" ", "").replace("×", "x")
    parts = re.findall(r"\d+(?:\.\d+)?", value)
    if not parts:
        return None
    total = 1.0
    for part in parts:
        total *= float(part)
    return total


def cost_table(cost: str) -> list[dict[str, str]]:
    """把「成本全景」里的表格解析成行。没有表格就返回空。"""
    lines = [line.strip() for line in cost.splitlines() if line.strip().startswith("|")]
    if len(lines) < 2:
        return []
    header = [cell.strip() for cell in lines[0].strip("|").split("|")]
    rows: list[dict[str, str]] = []
    for line in lines[1:]:
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != len(header):
            continue
        if all(set(cell) <= set("-: ") for cell in cells):
            continue
        rows.append(dict(zip(header, cells)))
    return rows


def cost_arithmetic_issues(cost: str) -> list[str]:
    """成本表内部的算术：折合标准实验 = BP / 10⁴，同一页各阶段 BP / 图数 应相同。

    解析不出数就跳过——四件套只要求写得出来，格式自由不算错，算错才算。
    """
    issues: list[str] = []
    rows = cost_table(cost)
    if not rows:
        return issues

    def cell(row: dict[str, str], *keys: str) -> str:
        for key in keys:
            for name, value in row.items():
                if key in name:
                    return value
        return ""

    ratios: list[float] = []
    for row in rows:
        bp = parse_scalar(cell(row, "BP"))
        images = parse_product(cell(row, "图数"))
        standard = parse_scalar(cell(row, "折合"))
        if bp and standard:
            expect = bp / STANDARD_BP
            if abs(expect - standard) > max(1.0, expect * COST_STANDARD_TOLERANCE):
                issues.append(
                    f"「成本全景」折合标准实验 {standard:g} 与 BP/10⁴ = {expect:g} 不符"
                )
        if bp and images:
            ratios.append(bp / images)
    if len(ratios) > 1:
        low, high = min(ratios), max(ratios)
        if high - low > max(1.0, high * COST_RATIO_TOLERANCE):
            issues.append(
                f"「成本全景」各阶段 BP/图数 不一致（{low:g} 与 {high:g}）："
                "同一页换了设定要在表里说明"
            )
    return issues


def settings_table(body: str) -> dict[str, str]:
    """从速览的「## 设定」抽 项 → 值。

    键由论文模板固定，所以五篇能直接对齐。单篇里看不出东西，并排放才行：
    五篇取值全同的维度是没被探索的，取值五花八门的是没法比较的。
    """
    block = section(body, SETTINGS)
    if not block:
        return {}
    rows: dict[str, str] = {}
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) < 2 or not cells[0] or set(cells[0]) <= set("-: "):
            continue
        if cells[0] == "项":
            continue
        rows[cells[0]] = cells[1]
    return rows


def clean_cell(value: str) -> str:
    text = re.sub(r"\s*\n\s*", " ", value).replace("**", "").replace("|", "/").strip()
    return text if text else PLACEHOLDER


def normalize(value: str) -> str:
    """把「同一件事的不同写法」压成同一个串。

    NFKC 让 µ（MICRO SIGN）与 μ（GREEK MU）相等、全角数字变半角；数字统一
    去掉多余的小数位，1.0 与 1 是同一个值。措辞层面的差异不归一，那是真的不同。
    """
    text = unicodedata.normalize("NFKC", value).casefold()
    text = re.sub(r"\s+", "", text)

    def tidy(match: re.Match[str]) -> str:
        number = float(match.group(0))
        return str(int(number)) if number == int(number) else str(number)

    return re.sub(r"\d+(?:\.\d+)?", tidy, text)


def setting_signal(values: list[str], short: list[str]) -> str:
    """一行取值能被怎么读。四种信号，对应四种不同的下一步。"""
    present = [(label, value) for label, value in zip(short, values) if value != PLACEHOLDER]
    if not present:
        return "`无取值`"
    if len(present) == 1:
        return "`单篇` 只有一篇有"
    if all(len(value) > SHORT_VALUE for _, value in present):
        return "`自由文本` 无法机械比对"
    groups: dict[str, list[str]] = {}
    for label, value in present:
        groups.setdefault(normalize(value), []).append(label)
    spelled = len({value for _, value in present})
    if len(groups) == 1:
        if spelled == 1:
            return "`全同` 没被探索"
        return "`全同·写法异` 归一后相等"
    if len(groups) == 2:
        few = min(groups.values(), key=len)
        if len(few) * 2 < len(present):
            return f"`二分` {'/'.join(few)} 是少数侧"
        return "`二分` 两侧接近均分"
    return f"`{len(groups)} 种写法` 先统一再比"


def expand_rows(order: list[str], tables: list[dict[str, str]]) -> list[tuple[str, list[str]]]:
    """把合并了多个量的键拆成逐项可比的行。

    模板把 ε、T、α、μ 塞进「ε / 步数 / 步长」一行，整行比只能得到「五篇写法都不同」。
    拆开才看得出 T 五篇全是 10、μ 只是 1 与 1.0 的写法差异。
    """
    rows: list[tuple[str, list[str]]] = []
    for key in order:
        values = [clean_cell(table.get(key, PLACEHOLDER)) for table in tables]
        parts = COMPOUND.get(key)
        if parts and all(value != PLACEHOLDER for value in values):
            pieces = [SPLIT_VALUE.split(value) for value in values]
            if all(len(piece) == len(parts) for piece in pieces):
                for index, part in enumerate(parts):
                    rows.append((part, [piece[index].strip() for piece in pieces]))
                continue
        rows.append((key, values))
    return rows


def matrix(bundle: Path, quiet: bool = False) -> int:
    pages = documents(bundle)
    digests = sorted(path for path in pages if path.name == "digest.md")
    if len(digests) < 2:
        if not quiet:
            print("跨篇矩阵至少需要两篇速览。单篇只能给出它自己的局限，给不出模式。")
        return 0
    columns = [path.parent.name for path in digests]
    tables = [settings_table(pages[path].body) for path in digests]
    order: list[str] = []
    for table in tables:
        for key in table:
            if key not in order:
                order.append(key)
    short = [f"P{index + 1}" for index in range(len(columns))]
    rows = expand_rows(order, tables)

    print("## 1 跨篇设定矩阵\n")
    print("所有篇取同一个值的维度，是没被探索过的；三种以上写法的维度，先统一才谈得上比较。\n")
    print("| 维度 | " + " | ".join(short) + " | 信号 |")
    print("|---" * (len(short) + 2) + "|")
    for label, values in rows:
        cells = [value if len(value) <= CELL_WIDTH else value[: CELL_WIDTH - 1] + "…" for value in values]
        print(f"| {label} | " + " | ".join(cells) + f" | {setting_signal(values, short)} |")
    print()
    print("论文编号：" + " · ".join(f"{letter} = {name}" for letter, name in zip(short, columns)))
    signals = {label: setting_signal(values, short) for label, values in rows}
    flat = [label for label, icon in signals.items() if icon.startswith("`全同`") and "写法异" not in icon]
    spelled = [label for label, icon in signals.items() if "写法异" in icon]
    sided = [label for label, icon in signals.items() if icon.startswith("`二分`")]
    loose = [label for label, icon in signals.items() if "种写法" in icon]
    free = [label for label, icon in signals.items() if "自由文本" in icon]
    if flat:
        print(f"\n全同维度 {len(flat)} 个：" + "、".join(flat) + "——所有篇一致，动其中任何一个都还是空白。")
    if spelled:
        print(f"\n只是写法不同 {len(spelled)} 个：" + "、".join(spelled) + "——归一后相等，改一处写法即可，别当成分歧。")
    if sided:
        print(f"\n少数侧 {len(sided)} 个：" + "、".join(sided) + "——单独那一篇写得不一样，先确认是笔误、简写，还是真的不同。")
    if loose:
        print(f"\n说不到一起 {len(loose)} 个：" + "、".join(loose) + "——值本身写得不一样，先统一口径再比。")
    if free:
        print(f"\n自由文本 {len(free)} 个：" + "、".join(free) + "——数字混在句子里，机器读不出可比性，要人读。")
    print()
    return 0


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

    if len(digests) >= 2:
        matrix(bundle)
    else:
        print("## 1 跨篇设定矩阵\n\n（速览不足两篇，跳过——单篇只能给出它自己的局限，给不出模式）\n")

    print("## 2 各篇「待核」\n")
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

    print("## 3 已有笔记")
    for path, page in notes:
        print(f"- {path.name} · {(page.meta or {}).get('title', '')}")
    print()

    print("## 4 已登记问题")
    for path, page in problems:
        status = (page.meta or {}).get("status", "?")
        print(f"- {path.name} · {status} · {(page.meta or {}).get('title', '')}")
    print()

    print("## 5 已排除（不得重提）")
    if DEAD_ENDS.exists():
        for row in DEAD_ENDS.read_text(encoding="utf-8").splitlines():
            if re.match(r"^\|\s*D-\d+", row):
                print(row)
    else:
        print("- （无排除记录）")
    print()

    print("## 6 评测口径小节")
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
    sub.add_parser("matrix", help="只输出跨篇设定矩阵")
    args = parser.parse_args()
    if args.command == "check":
        return run_check(BUNDLE)
    if args.command == "matrix":
        return matrix(BUNDLE)
    return scan(BUNDLE)


if __name__ == "__main__":
    sys.exit(main())
