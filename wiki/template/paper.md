---
type: Template
title: 公共论文模板
description: 给出原文分节要点，以及供人阅读的简体中文译本格式。
for_type: direction
defaults:
  status: draft
  coverage: stub
  tags:
  - paper
related:
  - /paper-reading.md
  - /glossary.md
---

# 公共论文模板

PDF 原文和图表由 `wiki.py ingest` 归档。下方的分节提示用于定位原文和核对覆盖情况，阅读判断写入 `thoughts/`。

## 中文译本

对抗样本的六个子方向共用此格式。投喂成功后，脚本输出的 `wiki.py translation-prompt` 命令会把公共提示词和当篇论文的路径一起交给当前会话，LLM 按 PDF 和英文抽取稿逐节翻译。[公共翻译提示词](paper-zh-CN.txt)

输出放在 `human/zh-CN/<领域>/<子方向>/<论文 slug>/`。普通 Markdown 目录页记录原文标题、版本和生成方式，以章节链接导航。

```markdown
# <中文论文标题>

*<原文标题>*

<作者与原文版本>。本译本由本次归档会话的 LLM 生成。[原始 PDF](pdf-relative-path/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | <页码> |
```

章节文件与原文章节同名。目录表只列出 PDF 中实际存在且已翻译的章节。章节页使用下列格式。

```markdown
# <原文小节编号和中文标题>

[中文目录](index.md) · [原始 PDF 第 N 页](pdf-relative-path/paper.pdf#page=N)

<完整正文译文，保留原文结构、公式、数值、图表和引用编号>

![图 N](assets-relative-path/figN.png)

**图 N.** <图注译文>
```

有图的章节使用原图链接。完成后加入 `human/zh-CN/index.md` 并运行 `translation_check.py`。常规 agent 检索和证据索引限定在 `wiki/`。

## Abstract

待整理。概括问题、主要主张和摘要报告的结果。

## Introduction

待整理。记录问题背景、研究动机和贡献。

## Related Work

待整理。记录原文中的相关研究或背景章节，并关联对应论文或概念。

## Method

待整理。记录问题、主要主张及适用范围。

## Experiment

待整理。记录数据、基线、实验设置与证据位置。 用脚注定位到原文。

## Acknowledge

待整理。记录致谢和资助信息。

## Conclusion

待整理。概括作者结论和适用范围，另标出阅读者的判断。

## Reference

待整理。记录用于继续检索的参考文献和原文编号。

## Appendix

待整理。定位补充实验、推导或复现材料。
