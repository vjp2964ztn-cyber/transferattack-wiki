#!/usr/bin/env python3
"""Check OKF 0.2 format, the repository schema, and strict links."""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError
from PIL import Image

from wiki_format import BUNDLE, RESERVED, SCHEMA, SLUG, Document, bundle_markdown, direction_types, expected_indexes
from wiki_format import group_labels, load_config, read_document
from wiki_format import PAPER_PDF, PAPER_SECTIONS, paper_origin, paper_scope, paper_template_sections, require_pdf
from wiki_format import HUMAN_TRANSLATIONS, PAPER_ASSETS, PDF_EXTRACTION, translation_dir
from paper_pdf import BEGIN, END, MANIFEST, extract_paper, extraction_requests

LAYERS = ("okf", "schema", "links", "spec", "translation")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
FOOTNOTE = re.compile(r"\[\^([^\]\s]+)\]")
REFERENCE = re.compile(r"\[([^\[\]\n]+)\]\[([^\[\]\n]*)\]")
ANCHOR = re.compile(r"""\s(?:id|name)=["']([^"']+)["']""", re.I)


def validator(path: Path) -> Draft202012Validator:
    schema = load_config(path)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def direction_validator(path: Path, paper_type: str) -> Draft202012Validator:
    try:
        check = validator(path)
    except FileNotFoundError as exc:
        raise ValueError(f"缺少方向 schema：{path}") from exc
    except (OSError, ValueError, yaml.YAMLError, SchemaError) as exc:
        raise ValueError(f"无法加载方向 schema {path}：{exc}") from exc
    try:
        declared = check.schema["properties"]["frontmatter"]["properties"]["type"]["const"]
    except (KeyError, TypeError):
        declared = None
    if declared != paper_type:
        raise ValueError(f"方向 schema 须声明 frontmatter.type 为 {paper_type}")
    return check


def schema_errors(check: Draft202012Validator, value: dict):
    for error in check.iter_errors(value):
        path = ".".join(str(part) for part in error.absolute_path)
        if error.validator == "contains" and "const" in error.validator_value:
            yield f"缺少章节 {error.validator_value['const']!r}"
        else:
            yield f"{path}: {error.message}" if path else error.message


def okf_errors(page: Document, bundle: Path, check: Draft202012Validator):
    if page.path.name == "spec.md":
        return
    # digest.md 在 RESERVED 里（不被当章节页），但内容有表格与判断，不能按索引校验
    if page.path.name not in RESERVED or page.path.name == "digest.md":
        if page.meta is None:
            yield "概念页缺少 YAML frontmatter"
        else:
            yield from schema_errors(check, page.meta)
        return

    if page.meta is not None:
        if page.path != bundle / "index.md" or page.meta != {"okf_version": "0.2"}:
            yield "仅 bundle 根索引可带 okf_version: \"0.2\" frontmatter"
    headings = page.headings()
    if not headings:
        yield "索引或日志缺少标题"
    if page.path.name == "log.md":
        dates = []
        for level, heading in headings:
            if level == 1:
                continue
            try:
                if level != 2 or not DATE.fullmatch(heading):
                    raise ValueError
                dates.append(date.fromisoformat(heading))
            except ValueError:
                yield f"日志日期标题应为 YYYY-MM-DD: {heading!r}"
        if dates != sorted(set(dates), reverse=True):
            yield "日志日期应唯一且从新到旧"
    else:
        items = []
        for token in page.tokens:
            if token.type == "table_open":
                yield "索引使用分组链接清单"
            elif token.type == "list_item_open":
                items.append(False)
            elif token.type == "inline" and items and any(
                child.type == "link_open" for child in token.children or []
            ):
                items[-1] = True
            elif token.type == "list_item_close" and not items.pop():
                yield "索引列表项必须包含 Markdown 链接"


def sections(page: Document) -> list[str]:
    return [name for level, name in page.headings() if level == 2]


def entity_errors(page: Document, *checks: Draft202012Validator):
    data = {"frontmatter": page.meta, "sections": sections(page)}
    for check in checks:
        yield from schema_errors(check, data)


def paper_key(resource: str):
    uri = urlsplit(resource)
    host = (uri.hostname or "").lower()
    path = uri.path.rstrip("/")
    if host in {"arxiv.org", "www.arxiv.org", "export.arxiv.org"}:
        if path.startswith(("/abs/", "/pdf/", "/html/")):
            paper_id = path.split("/", 2)[-1].removesuffix(".pdf")
            return "arxiv", re.sub(r"v[0-9]+$", "", paper_id, flags=re.I).lower()
    if host in {"doi.org", "dx.doi.org"}:
        return "doi", unquote(path).lower()
    return host, path, uri.query


def same_asset(path: Path, content: bytes) -> bool:
    """归档图表是否与 PDF 重提取结果一致。

    先比字节（命中时最快）；不等时退回像素比对。PNG 字节流受 Pillow、zlib
    版本与渲染平台影响，同一张图在不同机器上可以字节不同而像素完全相同，
    只比字节会把这类环境差异误报成内容损坏。
    """
    try:
        if path.read_bytes() == content:
            return True
        with Image.open(path) as archived, Image.open(io.BytesIO(content)) as fresh:
            if archived.size != fresh.size:
                return False
            return archived.convert("RGBA").tobytes() == fresh.convert("RGBA").tobytes()
    except (OSError, ValueError):
        return False


def extraction_errors(bundle: Path, folder: Path, chapters: list[Document]):
    manifest = folder / MANIFEST
    try:
        if not manifest.resolve().is_relative_to(bundle):
            raise ValueError("PDF 提取清单越出 bundle")
        requests = extraction_requests(manifest)
        expected = extract_paper(folder / PAPER_PDF, *requests)
        if json.loads(manifest.read_text(encoding="utf-8")) != expected.manifest:
            yield manifest, "PDF 提取清单与归档原文不一致"
    except (ValueError, OSError) as exc:
        yield manifest, f"无法核对 PDF 提取结果：{exc}"
        return

    if set(expected.chapters) != {page.path.stem for page in chapters}:
        yield manifest, "PDF 提取清单与实际章节页不一致"
    for page in chapters:
        section = page.path.stem
        span = expected.manifest["sections"].get(section)
        if span is None:
            continue
        if (page.body.count(BEGIN) != 1 or page.body.count(END) != 1
                or expected.block(section) not in page.body):
            yield page.path, "原文或图表区块与归档 PDF 提取结果不一致"
        if (page.meta or {}).get("resource") != f"{PAPER_PDF}#page={span['start'][0]}":
            yield page.path, "章节起始页与 PDF 提取结果不一致"
    for name, content in expected.images.items():
        image = folder / "assets" / name
        if not image.resolve().is_relative_to(bundle) or not image.is_file() or not same_asset(image, content):
            yield image, "原文图表缺失或与归档 PDF 提取结果不一致"


def paper_errors(bundle: Path, folder: Path, chapters: list[Document], paper_ids: dict):
    if not SLUG.fullmatch(folder.name):
        yield folder, "论文目录名应为论文标题的小写连字符形式"
    pdf = folder / PAPER_PDF
    page_count = None
    try:
        if not pdf.resolve().is_relative_to(bundle):
            raise ValueError("原始 PDF 越出 bundle")
        page_count = require_pdf(pdf)
    except FileNotFoundError:
        yield pdf, "论文目录缺少原始 PDF"
    except (OSError, ValueError) as exc:
        yield pdf, str(exc)
    if not chapters:
        yield folder, "论文目录至少需要一篇章节页"
        return
    if page_count is not None:
        yield from extraction_errors(bundle, folder, chapters)

    title = (chapters[0].meta or {}).get("paper_title")
    origin = paper_origin(chapters[0].meta or {})
    links = {page.path: set() for page in chapters}
    for page in chapters:
        meta = page.meta or {}
        if page.path.stem not in PAPER_SECTIONS or meta.get("section") != page.path.stem:
            yield page.path, "section 须为约定的章节名，并与文件名一致"
        if meta.get("paper_title") != title:
            yield page.path, "同一论文目录的 paper_title 须一致"
        if paper_origin(meta) != origin:
            yield page.path, "同一论文目录的 original 来源须一致"
        resource = meta.get("resource")
        if isinstance(resource, str) and page_count is not None:
            locator = re.fullmatch(r"paper\.pdf#page=([1-9][0-9]*)", resource)
            if locator and int(locator[1]) > page_count:
                yield page.path, f"PDF 页码 {locator[1]} 超出原文的 {page_count} 页"
        sources = meta.get("sources")
        if isinstance(sources, list) and not any(
            isinstance(source, dict) and source.get("resource") == resource for source in sources
        ):
            yield page.path, "sources 须包含本章节的 PDF resource"
        related = meta.get("related")
        for href in related if isinstance(related, list) else []:
            if isinstance(href, str):
                raw = unquote(href.partition("#")[0])
                base = bundle if raw.startswith("/") else folder
                target = Path(os.path.normpath(base / raw.lstrip("/")))
                if target in links:
                    links[page.path].add(target)

    if origin:
        try:
            key = paper_key(origin)
        except ValueError:
            key = None  # Malformed links are reported by the link checker.
        if key and not key[0]:
            yield folder, "original 来源须为外部原文 URL"
        elif key in paper_ids:
            yield folder, f"论文原文已登记于 {paper_ids[key].relative_to(bundle)}"
        elif key:
            paper_ids[key] = folder

    reverse = {page: set() for page in links}
    for page, targets in links.items():
        for target in targets:
            reverse[target].add(page)
    for graph in (links, reverse):
        visited = set()
        pending = [chapters[0].path]
        while pending:
            page = pending.pop()
            if page not in visited:
                visited.add(page)
                pending.extend(graph[page] - visited)
        if visited != graph.keys():
            yield folder, "所有章节须能沿 related 互相到达"
            break


def catalog_errors(bundle: Path, pages: dict, catalog: dict, check: Draft202012Validator):
    dirs = group_labels(catalog)
    scopes = direction_types(catalog)
    paper_types = check.schema["$defs"]["paper_direction"]["enum"]
    shared_template = Path("template/paper.md")
    if set(scopes.values()) != set(paper_types):
        yield bundle / "index.md", "wiki/schema/entities.yaml 的论文类型须与 wiki/schema/catalog.yaml 的方向名称一致"
    direction_checks = {}
    for scope, paper_type in sorted(scopes.items()):
        schema_path = bundle / scope / "schema.yaml"
        try:
            direction_checks[scope] = direction_validator(schema_path, paper_type)
        except ValueError as exc:
            yield schema_path, str(exc)
        for name in ("glossary.md", "template/paper.md"):
            path = bundle / scope / name
            if path not in pages:
                yield path, "缺少子方向必需的页面"
        path = bundle / scope / "template/paper.md"
        if path in pages:
            meta = pages[path].meta or {}
            if meta.get("type") != "Template" or meta.get("for_type") != paper_type:
                yield path, f"方向论文模板须为 type: Template，for_type: {paper_type}"
    for path in (bundle / "glossary.md", bundle / "log.md"):
        if path not in pages:
            yield path, "缺少公共入口"

    for path, expected in expected_indexes(bundle, catalog, pages).items():
        if path not in pages or path.read_text(encoding="utf-8") != expected:
            yield path, "索引需要刷新，运行 python wiki/scripts/wiki.py index"

    papers = {}
    for scope in scopes:
        parent = bundle / scope / "papers"
        if not parent.is_dir():
            continue
        for path in sorted(parent.iterdir()):
            if path.is_dir():
                papers[path] = []
            elif path.suffix.lower() == ".pdf":
                yield path, "原始 PDF 须在以论文命名的子目录中"
    problem_ids = {}
    templates = set()
    for path, page in pages.items():
        meta = page.meta or {}
        entity_type = meta.get("type")
        relative = path.relative_to(bundle)
        scope = relative.parent.parent
        chapter_scope = paper_scope(relative)
        paper_location = chapter_scope in scopes and path.name not in RESERVED
        if paper_location or entity_type in paper_types:
            if not paper_location:
                yield path, "论文章节须位于对应子方向的 papers/<论文名>/"
            else:
                papers.setdefault(path.parent, []).append(page)
                if chapter_scope in direction_checks:
                    for message in entity_errors(page, direction_checks[chapter_scope]):
                        yield path, f"方向 schema：{message}"
            for key in ("direction", "directions", "also_relevant_to"):
                if key in meta:
                    yield path, f"论文方向由 type 和目录共同标明，请移除 {key}"
        if (
            relative.parent.name == "thoughts"
            and scope in scopes
            and path.name not in RESERVED
            and entity_type != "Reflection"
        ):
            yield path, "thoughts/ 下的个人思考须使用 type: Reflection"
        if entity_type == "Problem":
            match = re.fullmatch(r"(P-\d{4})-[a-z0-9-]+", path.stem)
            if not match or relative.parent.name != "problems":
                yield path, "问题须使用 problems/P-0000-<slug>.md"
            elif match[1] in problem_ids:
                yield path, f"问题编号重复，已用于 {problem_ids[match[1]].relative_to(bundle)}"
            else:
                problem_ids[match[1]] = path
        if entity_type == "Template":
            target = meta.get("for_type")
            key = (relative.parent, target) if isinstance(target, str) else None
            if relative.parent.name != "template" or relative.parent not in dirs:
                yield path, "模板须位于公共、子方向或跨方向思考的 template/"
            if key and key in templates:
                yield path, f"同一作用域有多个 {target} 模板"
            if key:
                templates.add(key)
            if target == "direction" and relative != shared_template:
                yield path, "for_type: direction 用于公共论文模板，子方向模板填写方向名称"
            if target == "direction" or target in paper_types:
                try:
                    paper_template_sections(page)
                except ValueError as exc:
                    yield path, str(exc)
            elif isinstance(target, str) and target != "Finding":
                demo = {
                    "type": target, "title": "模板检查", "description": "检查模板章节。",
                }
                if target == "Problem":
                    demo.update(problem_type="P-GAP", problem_state="open", severity="medium")
                for error in schema_errors(check, {"frontmatter": demo, "sections": sections(page)}):
                    yield path, f"模板生成的 {target} 不符合 schema: {error}"

    paper_ids = {}
    for folder, chapters in papers.items():
        yield from paper_errors(bundle, folder, chapters, paper_ids)


def anchors(page: Document) -> set[str]:
    counts = defaultdict(int)
    result = set()
    for _, heading in page.headings():
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        if slug:
            suffix = counts[slug]
            candidate = slug if not suffix else f"{slug}-{suffix}"
            while candidate in result:
                suffix += 1
                candidate = f"{slug}-{suffix}"
            counts[slug] = suffix + 1
            result.add(candidate)
    for token in page.tokens:
        for child in [token, *(token.children or [])]:
            if child.type in {"html_inline", "html_block"}:
                result.update(ANCHOR.findall(child.content))
    return result


def resolve_link(href: str, origin: Path, bundle: Path, known_anchors: dict, *, resource=False, concept=False):
    if not href or re.search(r"[\x00-\x20\\]", href):
        return "空链接、空白或反斜杠"
    try:
        parsed = urlsplit(href)
        port = parsed.port
    except ValueError:
        return "URL 格式错误"
    if concept and (parsed.scheme or parsed.netloc or parsed.query):
        return "related 使用库内概念路径"
    if parsed.scheme in {"http", "https"}:
        if not parsed.hostname or parsed.username or parsed.password or port == 0:
            return "HTTP(S) URL 缺少有效主机或包含凭据"
        return None
    if parsed.scheme == "mailto" and not resource and "@" in parsed.path:
        return None
    if parsed.scheme or parsed.netloc:
        return "使用 HTTP(S) URL 或 bundle 内路径"

    raw_path = unquote(parsed.path)
    if "\x00" in raw_path or "\\" in raw_path:
        return "路径含无效字符"
    base = bundle if raw_path.startswith("/") else origin.parent
    target = (base / raw_path.lstrip("/")).resolve() if raw_path else origin
    if not target.is_relative_to(bundle):
        return "链接越出 bundle"
    if concept and (target.suffix != ".md" or target.name in RESERVED or target == origin.resolve()):
        return "related 须指向另一篇概念页"
    if target.is_dir():
        target = (target / "index.md").resolve()
        if not target.is_relative_to(bundle):
            return "索引越出 bundle"
    if not target.is_file():
        return "目标文件不存在"
    if parsed.fragment and target.suffix.lower() == ".md":
        if target not in known_anchors:
            known_anchors[target] = anchors(read_document(target))
        if unquote(parsed.fragment) not in known_anchors[target]:
            return "Markdown 锚点不存在"
    return None


def link_errors(page: Document, bundle: Path, known_anchors: dict):
    links = {}
    referenced_notes = set()
    defined_notes = set()
    undefined_references = set()
    for token in page.tokens:
        for child in [token, *(token.children or [])]:
            if child.type == "link_open":
                links[(child.attrGet("href") or "", False)] = "正文"
            elif child.type == "image":
                links[(child.attrGet("src") or "", False)] = "图片"
            elif child.type == "footnote_ref" and child.meta.get("label"):
                referenced_notes.add(child.meta["label"])
            elif child.type == "footnote_open" and child.meta.get("label"):
                defined_notes.add(child.meta["label"])
            elif child.type == "text":
                referenced_notes.update(FOOTNOTE.findall(child.content))
                for caption, label in REFERENCE.findall(child.content):
                    undefined_references.add(label or caption)
    for reference in page.env.get("references", {}).values():
        links[(reference["href"], False)] = "Markdown 引用定义"

    meta = page.meta or {}
    if isinstance(meta.get("resource"), str):
        links[(meta["resource"], True)] = "resource"
    source_ids = set()
    sources = meta.get("sources")
    for source in sources if isinstance(sources, list) else []:
        if not isinstance(source, dict):
            continue
        if isinstance(source.get("resource"), str):
            links[(source["resource"], True)] = "sources[].resource"
        label = source.get("id")
        if isinstance(label, str):
            if label in source_ids:
                yield f"sources[].id 重复: {label!r}"
            source_ids.add(label)
    related = meta.get("related")
    for href in related if isinstance(related, list) else []:
        if isinstance(href, str):
            failure = resolve_link(href, page.path, bundle, known_anchors, concept=True)
            if failure:
                yield f"related {href!r}: {failure}"
    for label in sorted(referenced_notes):
        if label not in source_ids:
            yield f"脚注 [^{label}] 缺少 sources[].id"
        if label not in defined_notes:
            yield f"脚注 [^{label}] 缺少正文定义"
    for label in sorted(undefined_references):
        yield f"Markdown 引用 [{label}] 缺少定义"
    for (href, resource), location in links.items():
        failure = resolve_link(href, page.path, bundle, known_anchors, resource=resource)
        if failure:
            yield f"{location} {href!r}: {failure}"


SPEC_RULE = re.compile(r"^#{2,}\s+(R\d+)\b", re.M)
SPEC_OVERRIDE = re.compile(r"^#{2,}\s+overrides\s+(R\d+)\b", re.M)
SPEC_OVERRIDE_BODY = re.compile(r"^#{2,}\s+overrides\s+(R\d+)\s*$([\s\S]*?)(?=^#{2,}\s|\Z)", re.M)
SPEC_FENCE = re.compile(r"```.*?```", re.S)


def spec_errors(bundle: Path, pages: dict[Path, Document]):
    """校验分层宪法的继承链。

    规则编号在文件内唯一；overrides 引用的是父链上的编号，两者不在同一编号空间，
    因此不比较跨层同号。层与层之间是否冲突只能人工判断，机器能查的是链是否成立。
    """
    root = (bundle / "spec.md").resolve()
    specs = {path.resolve(): page for path, page in pages.items() if path.name == "spec.md"}
    rules: dict[Path, list[str]] = {}
    overrides: dict[Path, set[str]] = {}
    parents: dict[Path, Path | None] = {}

    for path, page in specs.items():
        body = SPEC_FENCE.sub("", page.body)
        found = SPEC_RULE.findall(body)
        rules[path] = found
        overrides[path] = set(SPEC_OVERRIDE.findall(body))
        meta = page.meta or {}
        if path == root:
            parents[path] = None
            if "extends" in meta:
                yield path, "根宪法不应声明 extends"
            continue
        if len(found) != len(set(found)):
            yield path, "同一编号出现两次"
        extends = meta.get("extends")
        if not isinstance(extends, str) or not extends:
            yield path, "缺少 extends"
            parents[path] = None
            continue
        target = (path.parent / extends).resolve()
        if target.name != "spec.md" or not target.is_file():
            yield path, f"extends 指向的 {extends} 不存在或不是 spec.md"
            parents[path] = None
            continue
        if not target.is_relative_to(bundle.resolve()):
            yield path, "extends 越出 bundle"
        parents[path] = target

    for path in sorted(specs):
        chain_seen, current = [], path
        while current is not None:
            if current in chain_seen:
                yield path, "extends 成环"
                chain_seen = []
                break
            chain_seen.append(current)
            current = parents.get(current)
        if chain_seen and chain_seen[-1] != root:
            yield path, "继承链未抵达根宪法 spec.md"

        inherited: set[str] = set()
        visited = {path}
        current = parents.get(path)
        while current is not None and current not in visited:
            visited.add(current)
            inherited.update(rules.get(current, []))
            current = parents.get(current)
        for number in sorted(overrides[path]):
            if number not in inherited:
                yield path, f"overrides {number} 在父链上不存在"
        for number, rest in SPEC_OVERRIDE_BODY.findall(SPEC_FENCE.sub("", specs[path].body)):
            if not rest.strip():
                yield path, f"overrides {number} 没有写明理由"

        meta = specs[path].meta or {}
        review = meta.get("review_after")
        if isinstance(review, str):
            try:
                if date.fromisoformat(review) < date.today():
                    yield path, f"review_after {review} 已过期"
            except ValueError:
                yield path, "review_after 不是 ISO 日期"
        if "禁止" not in SPEC_FENCE.sub("", specs[path].body):
            yield path, "缺少禁止段——只有鼓励的规则没有约束力"

        state = meta.get("status")
        if state not in {"draft", "stable"}:
            yield path, f"status 必须是 draft 或 stable，当前 `{state}`"
        confirmed = meta.get("confirmed")
        if state == "stable":
            if not isinstance(confirmed, dict) or not confirmed.get("by"):
                yield path, "status: stable 但缺少 confirmed——宪法必须由人定稿"
            elif not str(confirmed.get("by", "")).startswith("human:"):
                yield path, f"confirmed.by 必须是 human:<标识>，当前 `{confirmed.get('by')}`"


def translation_targets(page: Document, token_type: str, attribute: str) -> set[tuple[Path, str]]:
    targets = set()
    for token in page.tokens:
        for child in token.children or []:
            if child.type != token_type:
                continue
            url = urlsplit(child.attrGet(attribute) or "")
            if url.path and not (url.scheme or url.netloc):
                targets.add(((page.path.parent / unquote(url.path)).resolve(), unquote(url.fragment)))
    return targets


def translation_errors(paper: Path, translation: Path, root: Path) -> list[str]:
    """译本的章节覆盖、总目录入口与链接。缺目录只报一条，不逐章刷屏。"""
    if not translation.is_dir():
        return [f"缺少整个中文译本目录 {translation.relative_to(root).as_posix()}"]
    manifest = json.loads((paper / PDF_EXTRACTION).read_text(encoding="utf-8"))
    chapters = {f"{name}.md": span["start"][0] for name, span in manifest["sections"].items()}
    expected = {"index.md", *chapters}
    # spec.md 与 digest.md 是保留文件名（译文树的宪法与速览），不是译文章节
    actual = {path.name for path in translation.glob("*.md")} - {"spec.md", "digest.md"}
    errors = [f"缺少译文页面 {name}" for name in sorted(expected - actual)]
    errors.extend(f"译文页面无对应章节 {name}" for name in sorted(actual - expected))

    index = translation / "index.md"
    pdf = paper / PAPER_PDF
    anchors = {}
    directory = root / HUMAN_TRANSLATIONS / "index.md"
    if not directory.is_file() or not directory.resolve().is_relative_to(directory.parent):
        errors.append("缺少有效的中文总目录 human/zh-CN/index.md")
    else:
        page = read_document(directory)
        failures = list(link_errors(page, root, anchors))
        if not failures and (index, "") not in translation_targets(page, "link_open", "href"):
            failures.append(f"缺少论文入口 {index.relative_to(root)}")
        errors.extend(f"中文总目录: {failure}" for failure in failures)
    for name in sorted(expected & actual):
        path = translation / name
        if not path.resolve().is_relative_to(translation):
            errors.append(f"{name}: 路径越出译本目录")
            continue
        page = read_document(path)
        failures = list(link_errors(page, root, anchors))
        if not failures:
            links = translation_targets(page, "link_open", "href")
            if name == "index.md":
                required = {(pdf, ""), *((translation / chapter, "") for chapter in chapters)}
            else:
                required = {(index, ""), (pdf, f"page={chapters[name]}")}
            for target, fragment in sorted(required - links):
                suffix = f"#{fragment}" if fragment else ""
                failures.append(f"缺少链接 {target.relative_to(root)}{suffix}")
            images = translation_targets(page, "image", "src")
            for filename, asset in manifest["assets"].items():
                if f"{asset['section']}.md" == name and (paper / PAPER_ASSETS / filename, "") not in images:
                    failures.append(f"缺少原文图片 {filename}")
        errors.extend(f"{name}: {failure}" for failure in failures)
    return errors


def run(bundle: Path, layers: set[str]) -> tuple[list[dict], int]:
    pages = {}
    failures = []

    def report(layer: str, path: Path, message: str):
        # 译本在 human/zh-CN 下，不在 bundle 内，退回仓库根取相对路径
        resolved = path.resolve()
        base = bundle if resolved.is_relative_to(bundle) else bundle.parent
        label = resolved.relative_to(base).as_posix() if resolved.is_relative_to(base) else resolved.as_posix()
        failures.append({"layer": layer, "page": label, "message": message})

    for path in bundle_markdown(bundle):
        try:
            if not path.resolve().is_relative_to(bundle):
                raise ValueError("文档路径越出 bundle")
            pages[path] = read_document(path)
        except (ValueError, OSError, yaml.YAMLError) as exc:
            report("okf", path, str(exc))

    if "okf" in layers:
        okf = validator(SCHEMA / "okf.yaml")
        for page in pages.values():
            for message in okf_errors(page, bundle, okf):
                report("okf", page.path, message)

    if "schema" in layers:
        schema = validator(SCHEMA / "entities.yaml")
        for page in pages.values():
            if page.path.name not in RESERVED or page.path.name == "digest.md":
                for message in entity_errors(page, schema):
                    report("schema", page.path, message)
        catalog = load_config(SCHEMA / "catalog.yaml")
        for path, message in catalog_errors(bundle, pages, catalog, schema):
            report("schema", path, message)

    if "links" in layers:
        known = {path: anchors(page) for path, page in pages.items()}
        for page in pages.values():
            try:
                for message in link_errors(page, bundle, known):
                    report("links", page.path, message)
            except (ValueError, OSError, yaml.YAMLError) as exc:
                report("links", page.path, str(exc))

    if "spec" in layers:
        for path, message in spec_errors(bundle, pages):
            report("spec", path, message)

    if "translation" in layers:
        # 投喂只做提取、不产译文，漏掉的一篇在这里暴露，而不是等人发现
        directory = bundle.parent / HUMAN_TRANSLATIONS / "index.md"
        reported_directory: set[str] = set()
        for paper in sorted({pdf.parent for pdf in bundle.rglob(PAPER_PDF)}):
            try:
                translation = translation_dir(bundle, paper)
                messages = translation_errors(paper, translation, bundle.parent)
            except (OSError, ValueError, yaml.YAMLError) as exc:
                report("translation", paper, str(exc))
                continue
            target = translation if translation.is_dir() else paper
            for message in messages:
                # 总目录对每篇论文重复校验，归并到总目录一处报一次
                if message.startswith("中文总目录: "):
                    if message in reported_directory:
                        continue
                    reported_directory.add(message)
                    report("translation", directory, message.removeprefix("中文总目录: "))
                else:
                    report("translation", target, message)

    return failures, len(pages)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, default=BUNDLE)
    parser.add_argument("--layer", choices=(*LAYERS, "all"), default="all")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    bundle = args.bundle.resolve()
    if not bundle.is_dir():
        parser.error(f"找不到 bundle: {bundle}")
    layers = set(LAYERS if args.layer == "all" else [args.layer])
    issues, pages = run(bundle, layers)
    if args.json:
        print(json.dumps({"pages": pages, "layers": sorted(layers), "errors": issues}, ensure_ascii=False, indent=2))
    else:
        for issue in issues:
            print(f"[{issue['layer']}] {issue['page']}  {issue['message']}")
        print(f"已检查 {pages} 个 Markdown 文件（{', '.join(sorted(layers))}），{len(issues)} 个错误。")
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
