---
type: Convention
title: 论文阅读与知识关联
description: 说明如何按 PDF 划分章节，记录原文位置、归档图表，并用 related 关联证据与思考。
related:
  - /glossary.md
  - /template/paper.md
---

# 论文阅读与知识关联

1. 按论文原题建目录，归档原始 PDF。按 PDF 的章节创建 Markdown 页，记录起始页。
2. 从论文索引选所需章节。阅读脚本提取的原文，公式、图表和多栏顺序对照 PDF。阅读判断写入 `thoughts/`，证据定位到段落、表、图或公式。
3. 将复制自原文的图表或补充文件存入该论文的 `assets/`，在对应章节保留图号和原文页码。
4. 用 frontmatter 的 `related` 连接章节，也可指向其他论文的章节或阅读思考。个人判断和问题可另记入方向的 `thoughts/`，并关联证据。

引用用法见[公共术语表](glossary.md)。
