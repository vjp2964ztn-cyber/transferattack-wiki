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
RESERVED = {"index.md", "log.md"}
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
OPTIONAL_SECTIONS = {"acknowledge", "appendix"}
PAPER_PDF = "paper.pdf"
PAPER_ASSETS = "assets"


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


def group_labels(catalog: dict) -> dict[Path, tuple[str, str]]:
    groups = {
        Path(): ("论文知识库", ""),
        Path("template"): ("公共模板", "论文提纲与研究记录模板。"),
    }
    for domain, entry in catalog["domains"].items():
        domain_path = Path(domain)
        groups[domain_path] = (entry["title"], entry["description"])
        groups[domain_path / "research"] = ("领域研究记录", "跨方向的协议、笔记、假设与待核问题。")
        for direction, entry in entry["directions"].items():
            scope = domain_path / direction
            groups[scope] = (entry["title"], entry["description"])
            groups[scope / "papers"] = ("论文", "每篇论文的原始 PDF 与章节。")
            groups[scope / "thoughts"] = ("个人思考", "用户和 agent 的阅读判断、疑问与想法。")
            groups[scope / "template"] = ("方向模板", "本方向的实体模板和阅读提纲。")
    return groups


def documents(bundle: Path) -> dict[Path, Document]:
    return {p: read_document(p) for p in sorted(bundle.rglob("*.md"))}


def markdown_label(text: str) -> str:
    return re.sub(r"([\\\[\]()\`*_<>])", r"\\\1", " ".join(text.split()))


def global_paper_navigation(catalog: dict) -> list[str]:
    lines = ["", "## 论文类型（`type`）", ""]
    for domain, entry in catalog["domains"].items():
        domain_path = quote(domain)
        lines.append(f"* [{markdown_label(entry['title'])}]({domain_path}/index.md) - "
                     f"{markdown_label(entry['description'])}")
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
        summary = (chapters["abstract"].meta or {}).get("description", "") if "abstract" in chapters else ""
        labels[folder.relative_to(bundle)] = (first.meta["paper_title"], str(summary))
        assets = folder / PAPER_ASSETS
        folders.add(assets)
        labels[assets.relative_to(bundle)] = ("附件", "原文图片、图表和补充文件。")

    indexes = {}
    for folder in sorted(folders):
        title, description = labels.get(folder.relative_to(bundle), (folder.name, ""))
        sections = {}
        for child in sorted(p for p in folders if p.parent == folder):
            if folder == bundle and child.name in catalog["domains"]:
                continue
            child_title, child_description = labels.get(child.relative_to(bundle), (child.name, ""))
            sections.setdefault("目录", []).append(
                (child_title, f"{quote(child.name)}/index.md", child_description)
            )
        if folder in paper_folders:
            sections["原文"] = [("原始 PDF", PAPER_PDF, "")]
            for name, label in PAPER_SECTIONS.items():
                page = paper_folders[folder].get(name)
                if page:
                    summary = str((page.meta or {}).get("description") or "")
                    sections.setdefault("章节", []).append((label, page.path.name, summary))
            description = ""
        elif folder.name == PAPER_ASSETS and folder.parent in paper_folders:
            if folder.is_dir():
                for asset in sorted(folder.iterdir()):
                    if asset.is_file() and not asset.name.startswith(".") and asset.suffix.lower() != ".md":
                        sections.setdefault("附件", []).append((asset.name, quote(asset.name), ""))
        else:
            for path, page in pages.items():
                if path.parent != folder or path.name == "index.md":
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
        lines.append(f"# {title}")
        if description:
            lines.extend(["", description])
        if folder == bundle and catalog["domains"]:
            lines.extend(global_paper_navigation(catalog))
        for section in ("目录", "原文", "章节", "附件", "条目", "待补", "日志"):
            if section not in sections:
                continue
            lines.extend(["", f"## {section}", ""])
            for name, href, summary in sections[section]:
                blurb = f" - {markdown_label(summary)}" if summary else ""
                lines.append(f"* [{markdown_label(name)}]({href}){blurb}")
        if not sections and (folder != bundle or not catalog["domains"]):
            lines.extend(["", "暂无条目。"])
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
