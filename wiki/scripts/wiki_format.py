"""Shared OKF document, Markdown, and catalog helpers."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import quote

import yaml
from markdown_it import MarkdownIt
from mdit_py_plugins.footnote import footnote_plugin
from pypdf import PdfReader
from pypdf.errors import PyPdfError

BUNDLE = Path(__file__).resolve().parent.parent
SCHEMA = BUNDLE / "schema"
RESERVED = {"index.md", "log.md", "spec.md", "digest.md"}
DIGEST_PAGE = "digest.md"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)^---[ \t]*\r?$(?:\n|\Z)", re.M | re.S)
MARKDOWN = MarkdownIt("commonmark").enable("table").use(footnote_plugin)
PAPER_SECTIONS = {
    "abstract": "Abstract",
    "introduction": "Introduction",
    "related-work": "Related Work",
    "method": "Method",
    "experiment": "Experiment",
    "acknowledge": "Acknowledge",
    "conclusion": "Conclusion",
    "reference": "Reference",
    "appendix": "Appendix",
}
PAPER_PDF = "paper.pdf"
PAPER_ASSETS = "assets"
PDF_EXTRACTION = "extraction.json"
HUMAN_TRANSLATIONS = Path("human/zh-CN")


class FrontmatterLoader(yaml.SafeLoader):
    """Keep ISO 8601 strings as written and reject duplicate keys."""

    yaml_implicit_resolvers = {
        key: [(tag, pattern) for tag, pattern in entries if tag != "tag:yaml.org,2002:timestamp"]
        for key, entries in yaml.SafeLoader.yaml_implicit_resolvers.items()
    }

    def construct_mapping(self, node, deep=False):
        keys = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=False)
            if not isinstance(key, str) or key in keys:
                raise yaml.constructor.ConstructorError(
                    None, None, f"frontmatter 键必须是唯一的字符串: {key!r}", key_node.start_mark
                )
            keys.add(key)
        return super().construct_mapping(node, deep=deep)


def load_config(path: Path) -> dict:
    return yaml.load(path.read_text(encoding="utf-8"), Loader=FrontmatterLoader)


@dataclass
class Document:
    path: Path
    meta: dict | None
    body: str
    env: dict = field(default_factory=dict)
    tokens: list = field(default_factory=list)

    def headings(self) -> list[tuple[int, str]]:
        return [
            (int(token.tag[1]), heading_text(self.tokens[i + 1]))
            for i, token in enumerate(self.tokens[:-1])
            if token.type == "heading_open"
        ]


def heading_text(token) -> str:
    return "".join(
        child.content for child in token.children or []
        if child.type in {"text", "code_inline", "image"}
    )


def read_document(path: Path) -> Document:
    text = path.read_text(encoding="utf-8-sig")
    meta = None
    body = text
    if re.match(r"\A---[ \t]*(?:\r?\n|\Z)", text):
        match = FRONTMATTER.match(text)
        if not match:
            raise ValueError("frontmatter 分隔符不完整")
        meta = yaml.load(match[1], Loader=FrontmatterLoader)
        if not isinstance(meta, dict):
            raise ValueError("frontmatter 必须是 YAML 映射")
        body = text[match.end():]
    result = Document(path, meta, body)
    result.tokens = MARKDOWN.parse(body, result.env)
    return result


def document_text(meta: dict, body: str) -> str:
    frontmatter = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=100)
    return f"---\n{frontmatter}---\n\n{body.strip()}\n"


def direction_types(catalog: dict) -> dict[Path, str]:
    return {
        Path(domain) / direction: entry["title"]
        for domain, metadata in catalog["domains"].items()
        for direction, entry in metadata["directions"].items()
    }


def paper_scope(relative: Path) -> Path | None:
    if len(relative.parts) == 5 and relative.parts[2] == "papers":
        return Path(*relative.parts[:2])
    return None


def translation_dir(bundle: Path, paper: Path) -> Path:
    if not paper.is_relative_to(bundle):
        raise ValueError("请指定 Wiki 内的论文目录")
    scope = paper_scope(paper.relative_to(bundle) / "index.md")
    if scope is None:
        raise ValueError("请指定 Wiki 内的论文目录")
    human = bundle.parent / HUMAN_TRANSLATIONS
    folder = (human / scope / paper.name).resolve()
    if not folder.is_relative_to(human):
        raise ValueError("译本路径越出 human/zh-CN")
    return folder


def paper_origin(meta: dict) -> str | None:
    sources = meta.get("sources")
    for entry in sources if isinstance(sources, list) else []:
        if isinstance(entry, dict) and entry.get("id") == "original" and isinstance(entry.get("resource"), str):
            return entry["resource"]
    return None


def require_pdf(path: Path) -> int:
    with path.open("rb") as pdf:
        if pdf.read(5) != b"%PDF-":
            raise ValueError(f"缺少 PDF 文件签名: {path}")
        pdf.seek(0)
        try:
            pages = len(PdfReader(pdf).pages)
        except PyPdfError as exc:
            raise ValueError(f"无法读取 PDF: {path}") from exc
    if not pages:
        raise ValueError(f"PDF 没有页面: {path}")
    return pages


def paper_template_sections(page: Document) -> dict[str, str]:
    headings = [
        (token.map[0], heading_text(page.tokens[i + 1]))
        for i, token in enumerate(page.tokens)
        if token.type == "heading_open" and token.tag == "h2" and token.map
    ]
    lines = page.body.splitlines()
    blocks = {}
    for i, (start, heading) in enumerate(headings):
        if heading in blocks:
            raise ValueError(f"论文模板的章节重复: {heading}")
        stop = headings[i + 1][0] if i + 1 < len(headings) else len(lines)
        blocks[heading] = "\n".join(lines[start + 1:stop]).strip()
    missing = [heading for heading in PAPER_SECTIONS.values() if not blocks.get(heading)]
    if missing:
        raise ValueError("论文模板缺少章节提纲: " + ", ".join(missing))
    return {name: blocks[heading] for name, heading in PAPER_SECTIONS.items()}


@dataclass(frozen=True)
class IndexLabel:
    title: str
    summary: str = ""
    introduction: str = ""


def group_labels(catalog: dict) -> dict[Path, IndexLabel]:
    groups = {
        Path(): IndexLabel("论文知识库", introduction=catalog.get("introduction", "")),
        Path("template"): IndexLabel(
            "公共模板", "论文、个人思考与研究假设的写作提纲。",
            "为原始 PDF 建章节页时使用论文提纲。记录读者判断时使用个人思考模板，"
            "需要明确对照和判定标准时使用假设模板。",
        ),
    }
    for domain, entry in catalog["domains"].items():
        domain_path = Path(domain)
        groups[domain_path] = IndexLabel(entry["title"], entry["description"], entry.get("introduction", ""))
        thoughts = domain_path / "thoughts"
        groups[thoughts] = IndexLabel(
            "跨方向思考", "跨方向的阅读笔记、研究假设、待核问题和评测资料。",
            "这里汇集涉及多个方向的判断与待核事项。阅读笔记记录问题的来路，假设列出对照和判定标准，"
            "问题页追踪证据缺口。比较论文结果时可查评测协议，核对实现时可查代码地图。",
        )
        groups[thoughts / "notes"] = IndexLabel(
            "跨方向阅读笔记", "问题缘由、现有依据和作者的初步判断。",
            "从这里追溯研究问题如何提出，以及判断依据来自哪些论文章节。"
            "有明确对照和判定标准的后续研究见假设目录。",
        )
        groups[thoughts / "hypotheses"] = IndexLabel(
            "可检验假设", "按条件、对照组和判定标准整理待验证的想法。",
            "假设页说明要区分哪些解释、如何设计对照，以及什么结果支持或推翻判断。"
            "验证状态和依赖项记录在各页。",
        )
        groups[thoughts / "problems"] = IndexLabel(
            "待核问题", "影响结果解释或复现的证据缺口及其核验状态。",
            "各条目记录需要核对的论文证据、实现路径或实验条件，以及关闭问题所需的证据。",
        )
        groups[thoughts / "template"] = IndexLabel(
            "跨方向思考模板", "为阅读笔记、可检验假设和待核问题提供固定格式。",
            "按记录的用途选择模板。笔记整理阅读判断，假设定义对照和判定条件，问题追踪可定位的证据缺口。",
        )
        for direction, entry in entry["directions"].items():
            scope = domain_path / direction
            title = entry["title"]
            focus = entry.get("reading_focus", "主要贡献与实验依据")
            question = entry.get("thought_question", "哪些证据能够支撑当前的阅读判断？")
            groups[scope] = IndexLabel(title, entry["description"], entry.get("introduction", ""))
            groups[scope / "papers"] = IndexLabel(
                f"{title} 论文", f"查找涉及{focus}的论文与原文证据。",
                f"此处按原始标题列出 `type: {title}` 的论文。每篇论文的索引直达 PDF、章节与已归档图表。"
                f"阅读时重点核对{focus}。",
            )
            groups[scope / "thoughts"] = IndexLabel(
                f"{title} 个人思考", f"记录围绕{focus}的判断、疑问和改进线索。",
                f"{question} 此处保存用户和 agent 的阅读判断，通常关联相关论文的具体章节和对照证据。",
            )
            groups[scope / "template"] = IndexLabel(
                f"{title} 阅读模板", f"按章节记录{focus}。",
                f"在本方向登记论文时，这份提纲为各章提供记录重点。优先标出{focus}对应的原文位置。",
            )
    return groups


EVOLUTION_DIR = "agent"


def bundle_markdown(bundle: Path) -> list[Path]:
    """OKF bundle pages. `wiki/agent/` holds WikiSkill evolution state and is not a bundle."""
    return sorted(
        path for path in bundle.rglob("*.md")
        if not path.is_relative_to(bundle / EVOLUTION_DIR)
    )


def documents(bundle: Path) -> dict[Path, Document]:
    return {p: read_document(p) for p in bundle_markdown(bundle)}


def markdown_label(text: str) -> str:
    return re.sub(r"([\\\[\]()\`*_<>])", r"\\\1", " ".join(text.split()))


def global_paper_navigation(catalog: dict) -> list[str]:
    lines = ["", "## 论文类型（`type`）", ""]
    for domain, entry in catalog["domains"].items():
        domain_path = quote(domain)
        lines.append(
            f"* [{markdown_label(entry['title'])}]({domain_path}/index.md) · "
            f"[跨方向思考]({domain_path}/thoughts/index.md) - {markdown_label(entry['description'])}"
        )
        for direction, metadata in entry["directions"].items():
            href = f"{domain_path}/{quote(direction)}"
            lines.append(
                f"  * [{markdown_label(metadata['title'])}]({href}/index.md) · "
                f"[论文]({href}/papers/index.md) · [思考]({href}/thoughts/index.md) - "
                f"{markdown_label(metadata['description'])}"
            )
    return lines


def expected_indexes(bundle: Path, catalog: dict, pages: dict[Path, Document]) -> dict[Path, str]:
    labels = group_labels(catalog)
    folders = {bundle / group for group in labels}
    paper_folders = {}
    for path in pages:
        folders.update(parent for parent in path.parents if parent == bundle or bundle in parent.parents)
        relative = path.relative_to(bundle)
        meta = pages[path].meta or {}
        paper_title = meta.get("paper_title")
        if paper_scope(relative) and isinstance(paper_title, str):
            paper_folders.setdefault(path.parent, {})[path.stem] = pages[path]

    for folder, chapters in paper_folders.items():
        first = next(iter(chapters.values()))
        abstract = chapters.get("abstract")
        summary = (abstract.meta or {}).get("description", "") if abstract else ""
        paper_type = first.meta.get("type", "")
        introduction = f"论文类型为 `{paper_type}`。章节条目标明 PDF 起始页，图表附件可单独查看。"
        if summary and paper_type:
            introduction = f"{summary}\n\n{introduction}"
        labels[folder.relative_to(bundle)] = IndexLabel(first.meta["paper_title"], str(summary), introduction)
        assets = folder / PAPER_ASSETS
        folders.add(assets)
        labels[assets.relative_to(bundle)] = IndexLabel(
            "原文图表与附件", "单独查看论文图表与补充文件。",
            "这里收录从 PDF 归档的图表和补充材料。章节中保留图号与原文页码，便于回看上下文。",
        )

    indexes = {}
    for folder in sorted(folders):
        label = labels.get(folder.relative_to(bundle), IndexLabel(folder.name))
        sections = {}
        for child in sorted(p for p in folders if p.parent == folder):
            if folder == bundle and child.name in catalog["domains"]:
                continue
            child_label = labels.get(child.relative_to(bundle), IndexLabel(child.name))
            sections.setdefault("目录", []).append(
                (child_label.title, f"{quote(child.name)}/index.md", child_label.summary)
            )
        if folder in paper_folders:
            chapters = paper_folders[folder]
            if (folder / DIGEST_PAGE).is_file():
                sections["速览"] = [(
                    "论文速览",
                    DIGEST_PAGE,
                    "先读这一页：主张、设定、关键数字、局限与待核。",
                )]
            sections["原文"] = [("原始 PDF", PAPER_PDF, "归档全文与原始图表。")]
            if (folder / PDF_EXTRACTION).is_file():
                sections["原文"].append(("PDF 提取清单", PDF_EXTRACTION, "逐节页行范围和图表来源。"))
            origin = paper_origin(next(iter(chapters.values())).meta or {})
            if origin:
                href = quote(origin, safe=":/?#[]@!$&'()*+,;=%")
                sections["原文"].append(("原文来源", f"<{href}>", "核对公开版本和书目信息。"))
            for name, heading in PAPER_SECTIONS.items():
                page = chapters.get(name)
                if page:
                    meta = page.meta or {}
                    summary = "" if name == "abstract" and label.summary else str(meta.get("description") or "")
                    page_start = re.fullmatch(r"paper\.pdf#page=([1-9][0-9]*)", str(meta.get("resource", "")))
                    if page_start:
                        summary = f"PDF 第 {page_start.group(1)} 页起。{summary}"
                    sections.setdefault("章节", []).append((heading, page.path.name, summary))
        elif folder.name == PAPER_ASSETS and folder.parent in paper_folders:
            if folder.is_dir():
                for asset in sorted(folder.iterdir()):
                    if asset.is_file() and not asset.name.startswith(".") and asset.suffix.lower() != ".md":
                        sections.setdefault("附件", []).append((asset.name, quote(asset.name), ""))
        else:
            for path, page in pages.items():
                if path.parent != folder or path.name in RESERVED:
                    continue
                meta = page.meta or {}
                if path.name == "log.md":
                    section, name, summary = "日志", "变更日志", "按日期记录知识库的更新。"
                else:
                    section = "待补" if meta.get("coverage") == "stub" else "条目"
                    name = str(meta.get("title") or path.stem)
                    summary = str(meta.get("description") or "")
                sections.setdefault(section, []).append((name, quote(path.name), summary))

        lines = ['---', 'okf_version: "0.2"', '---', ''] if folder == bundle else []
        lines.append(f"# {label.title}")
        lines.extend(["", "> 本层规则：[spec.md](spec.md)；未写明的条款继承上层。"])
        description = label.introduction or label.summary
        if description:
            lines.extend(["", description])
        if folder == bundle and catalog["domains"]:
            lines.extend(global_paper_navigation(catalog))
        for section in ("目录", "速览", "原文", "章节", "附件", "条目", "待补", "日志"):
            if section not in sections:
                continue
            lines.extend(["", f"## {section}", ""])
            for name, href, summary in sections[section]:
                blurb = f" - {markdown_label(summary)}" if summary else ""
                lines.append(f"* [{markdown_label(name)}]({href}){blurb}")
        if not sections and (folder != bundle or not catalog["domains"]):
            empty = {
                "papers": "本方向暂无已归档论文。",
                "thoughts": "本方向暂无思考记录。",
                PAPER_ASSETS: "本论文暂无单独归档的附件。",
            }
            lines.extend(["", empty.get(folder.name, "暂无条目。")])
        indexes[folder / "index.md"] = "\n".join(lines) + "\n"
    return indexes


def template_path(bundle: Path, scope: Path, entity_type: str, pages: dict[Path, Document]) -> Path:
    for folder in (bundle / scope / "template", bundle / "template"):
        matches = [
            path for path, page in pages.items()
            if path.parent == folder and (page.meta or {}).get("for_type") == entity_type
        ]
        if len(matches) > 1:
            raise ValueError(f"{folder}: {entity_type} 有多个模板")
        if matches:
            return matches[0]
    raise ValueError(f"{scope}: 找不到 {entity_type} 的模板")
