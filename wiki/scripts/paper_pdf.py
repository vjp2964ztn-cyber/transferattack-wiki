#!/usr/bin/env python3
"""Extract section text and images from an archived PDF."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
from dataclasses import dataclass, replace
from pathlib import Path
from urllib.parse import quote

import pypdfium2 as pdfium
from pypdf import PdfReader
from pypdf.errors import PyPdfError

try:  # pypdf >= 7 提供运行时配置对象
    from pypdf import get_configuration, overwrite_configuration
except ImportError:  # pypdf 5.x/6.x 把限流写成 filters 模块常量
    get_configuration = overwrite_configuration = None  # type: ignore[assignment]

from wiki_format import PAPER_SECTIONS, PDF_EXTRACTION as MANIFEST, SLUG, markdown_label

BEGIN = "<!-- pdf-extraction:start -->"
END = "<!-- pdf-extraction:end -->"
# pypdf 7 默认把单条流的解压输出卡在 75 MB。期刊论文常把整页扫描成位图放进
# 单个流，一条 9 MB 的 TIFS 论文就能超过它，报 "Limit reached while decompressing"。
# 放宽到 400 MB 仍是防御性上限，只避免把正常论文当压缩炸弹拒收。
STREAM_LIMIT = 400_000_000


def relax_stream_limits():
    """把单条流的解压上限放宽到 STREAM_LIMIT，兼容 pypdf 5/6 与 7+。

    pypdf 7 用配置对象（get_configuration/overwrite_configuration）；5.x、6.x
    把上限写成 pypdf.filters 的模块级常量，解压时读的是全局，所以直接改常量即可。
    """
    if get_configuration is not None and overwrite_configuration is not None:
        overwrite_configuration(
            replace(
                get_configuration(),
                zlib_maximum_output_length=STREAM_LIMIT,
                image_maximum_buffer_size=STREAM_LIMIT,
                maximum_declared_stream_length=STREAM_LIMIT,
            )
        )
        return
    from pypdf import filters as _filters

    for _name in (
        "ZLIB_MAX_OUTPUT_LENGTH",
        "MAX_ARRAY_BASED_STREAM_OUTPUT_LENGTH",
        "JBIG2_MAX_OUTPUT_LENGTH",
        "LZW_MAX_OUTPUT_LENGTH",
        "RUN_LENGTH_MAX_OUTPUT_LENGTH",
        "ZLIB_MAX_RECOVERY_INPUT_LENGTH",
        "FLATE_MAX_ROW_LENGTH",
        "FLATE_MAX_BUFFER_SIZE",
    ):
        if hasattr(_filters, _name):
            setattr(_filters, _name, STREAM_LIMIT)


ALIASES = {
    "abstract": r"abstract|summary",
    "introduction": r"introduction",
    "related-work": r"related work(?:s)?|backgrounds?|background and related work|prior work|preliminaries",
    "method": r"methods?|methodology|materials and methods|approach|proposed (?:method|approach)",
    "experiment": r"experiments?|experimental (?:results|evaluation|setup)|evaluation|results",
    "conclusion": r"conclusions?|conclusions? and (?:future work|discussion)|discussion and conclusions?",
    "acknowledge": r"acknowledg(?:e)?ments?|funding",
    "reference": r"references|bibliography",
    "appendix": r"appendix|appendices|supplementary (?:material|materials)",
}
MAJOR_NUMBER = re.compile(r"^(?:[0-9]+|[IVXLCDM]+)[.)]\s+", re.I)
SELECTOR = re.compile(r"([a-z-]+)(?:=([1-9][0-9]*)(?::([1-9][0-9]*))?)?")


@dataclass
class Extraction:
    manifest: dict
    chapters: dict[str, str]
    images: dict[str, bytes]

    def manifest_bytes(self) -> bytes:
        return (json.dumps(self.manifest, ensure_ascii=False, indent=2) + "\n").encode()

    def block(self, name: str) -> str:
        source = self.chapters[name]
        longest = max((len(run) for run in re.findall(r"`+", source)), default=0)
        fence = "`" * max(3, longest + 1)
        parts = [BEGIN, "", "## 原文", "", fence + "text", source, fence]
        figures = [
            f"![{markdown_label(filename)} · PDF 第 {figure['page']} 页](assets/{quote(filename)})"
            for filename, figure in self.manifest["assets"].items() if figure["section"] == name
        ]
        if figures:
            parts.extend(["", "## 原文图表", "", *figures])
        return "\n".join([*parts, "", END])


def headings(lines: list[tuple[int, int, str]]) -> dict[str, list[int]]:
    found: dict[str, list[int]] = {}
    discussions = []
    for i, (_, _, line) in enumerate(lines):
        heading = MAJOR_NUMBER.sub("", line.strip())
        if re.fullmatch(r"discussion", heading, re.I):
            discussions.append(i)
        for section, pattern in ALIASES.items():
            if re.fullmatch(pattern, heading, re.I) or (
                section == "abstract" and re.match(r"^abstract\s*[—–.:]\s*\S", heading, re.I)
            ):
                found.setdefault(section, []).append(i)
                break
    if len(discussions) == 1:
        found.setdefault("conclusion", discussions)
    return found


def select_chapters(lines, candidates, requests):
    selections = {}
    for request in requests or candidates:
        match = SELECTOR.fullmatch(request)
        if match is None or match[1] not in PAPER_SECTIONS or match[1] in selections:
            raise ValueError(f"章节须为唯一的 NAME[=PAGE[:LINE]]：{request}")
        name, page, line = match.groups()
        if line:
            options = [i for i, item in enumerate(lines) if item[:2] == (int(page), int(line))]
        else:
            options = [i for i in candidates.get(name, []) if not page or lines[i][0] == int(page)]
        if len(options) != 1:
            locations = ", ".join(f"{lines[i][0]}:{lines[i][1]}" for i in candidates.get(name, []))
            raise ValueError(f"{name} 无法确定起始位置（候选：{locations or '无'}）。请用 --section {name}=PAGE:LINE。")
        if not lines[options[0]][2].strip() or options[0] in selections.values():
            raise ValueError(f"{name} 的起始行为空或与其他章节重合")
        selections[name] = options[0]
    if not selections:
        raise ValueError("PDF 中找不到章节标题，请指定 --section NAME=PAGE:LINE。扫描件需先 OCR。")

    starts = set(selections.values())
    for name, options in candidates.items():
        if name not in selections and len(options) == 1:
            starts.add(options[0])
    ordered = sorted(starts)
    ends = dict(zip(ordered, ordered[1:] + [len(lines)]))
    chapters = {}
    spans = {}
    for name in PAPER_SECTIONS:
        if name in selections:
            start = selections[name]
            end = ends[start]
            body = "\n".join(line for _, _, line in lines[start:end]).strip()
            if not any(line.strip() for _, _, line in lines[start + 1:end]):
                raise ValueError(f"{name} 没有可提取的正文")
            chapters[name] = body
            spans[name] = {"start": list(lines[start][:2]), "end": list(lines[end - 1][:2])}
    return chapters, spans


def png(image) -> bytes:
    stream = io.BytesIO()
    image.convert("RGBA").save(stream, format="PNG")
    return stream.getvalue()


def figure_spec(request: str) -> tuple[str, str, int, list[float]]:
    name, separator, value = request.partition("=")
    fields = value.split(",")
    if not separator or not SLUG.fullmatch(name) or len(fields) != 6 or fields[0] not in PAPER_SECTIONS:
        raise ValueError(f"图表格式为 NAME=SECTION,PAGE,LEFT,TOP,RIGHT,BOTTOM：{request}")
    try:
        return name + ".png", fields[0], int(fields[1]), [float(x) for x in fields[2:]]
    except ValueError as exc:
        raise ValueError(f"图表页码或坐标无效：{request}") from exc


def crop_figures(path, requests, spans):
    if not requests:
        return {}, {}
    images = {}
    metadata = {}
    with pdfium.PdfDocument(path) as pdf:
        for request in requests:
            name, section, page, box = figure_spec(request)
            if name in images or section not in spans or not 1 <= page <= len(pdf):
                raise ValueError(f"图表重名、章节未收录或页码越界：{request}")
            if not spans[section]["start"][0] <= page <= spans[section]["end"][0]:
                raise ValueError(f"{name} 的 PDF 页码不在 {section} 范围内")
            left, top, right, bottom = box
            source = pdf[page - 1]
            try:
                width, height = source.get_size()
                if not (0 <= left < right <= width and 0 <= top < bottom <= height):
                    raise ValueError(f"{name} 的裁切范围超出 PDF 第 {page} 页")
                scale = 2.5
                bitmap = source.render(scale=scale)
                try:
                    images[name] = png(bitmap.to_pil().crop(tuple(round(x * scale) for x in box)))
                finally:
                    bitmap.close()
            finally:
                source.close()
            metadata[name] = {"page": page, "kind": "crop", "section": section, "box": box}
    return images, metadata


def pdf_lines(reader: PdfReader) -> list[tuple[int, int, str]]:
    return [
        (page_no, line_no, text.rstrip())
        for page_no, page in enumerate(reader.pages, 1)
        for line_no, text in enumerate(page.extract_text().splitlines(), 1)
    ]


def extract_paper(path: Path, sections: list[str], figures: list[str], min_image_area: int = 0) -> Extraction:
    """抽取章节与图表。min_image_area 大于 0 时跳过像素面积更小的嵌入图像。

    少数 PDF 会把一张大位图切成上千条窄条嵌入（TIM 的图 3 被切成 2708 个
    50×N 碎片），逐张归档只会得到一堆读不出内容的碎块。该参数按篇生效：
    不传时为 0，行为与既有归档完全一致，历史清单不会因这次改动而失配。
    """
    relax_stream_limits()
    try:
        with path.open("rb") as stream:
            digest = hashlib.sha256()
            for chunk in iter(lambda: stream.read(65536), b""):
                digest.update(chunk)
            stream.seek(0)
            reader = PdfReader(stream)
            lines = pdf_lines(reader)
            chapters, spans = select_chapters(lines, headings(lines), sections)
            images, metadata = crop_figures(path, figures, spans)
            for number, page in enumerate(reader.pages, 1):
                owners = [name for name, span in spans.items() if span["start"][0] <= number <= span["end"][0]]
                for index, image in enumerate(page.images, 1):
                    if min_image_area and image.image.width * image.image.height < min_image_area:
                        continue
                    name = f"page-{number:02d}-image-{index:02d}.png"
                    if name in images:
                        raise ValueError(f"图表文件名重复：{name}")
                    images[name] = png(image.image)
                    metadata[name] = {
                        "page": number, "kind": "embedded", "section": owners[0] if len(owners) == 1 else None,
                    }
    except (PyPdfError, pdfium.PdfiumError, NotImplementedError) as exc:
        raise ValueError(f"PDF 提取失败：{exc}") from exc
    manifest = {
        "version": 1, "pdf_sha256": digest.hexdigest(), "section_requests": sections,
        "figure_requests": figures, "sections": spans, "assets": metadata,
    }
    if min_image_area:
        manifest["min_image_area"] = min_image_area
    return Extraction(manifest, chapters, images)


def extraction_requests(path: Path) -> tuple[list[str], list[str], int]:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict) or manifest.get("version") != 1:
        raise ValueError("提取清单的版本无效")
    result = []
    for key in ("section_requests", "figure_requests"):
        values = manifest.get(key)
        if not isinstance(values, list) or not all(isinstance(value, str) for value in values):
            raise ValueError(f"提取清单的 {key} 必须为字符串列表")
        result.append(values)
    area = manifest.get("min_image_area", 0)
    if not isinstance(area, int) or isinstance(area, bool) or area < 0:
        raise ValueError("提取清单的 min_image_area 必须为非负整数")
    return result[0], result[1], area


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    lines = pdf_lines(PdfReader(args.pdf))
    for name, positions in headings(lines).items():
        for position in positions:
            page, line, text = lines[position]
            print(f"{name}={page}:{line}  {text.strip()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
