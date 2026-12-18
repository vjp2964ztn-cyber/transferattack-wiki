---
type: Spec
title: assets · Foolmix 图表
description: Foolmix 图表归档：Fig.1–11 为矢量图，用 --figure 手工裁切；另有 10 张 PDF 嵌入位图（含作者照片）。记录文件名、图号、页码与归属章节。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-18T17:42:11+08:00
review_after: 2027-06-18
---

# assets · Foolmix 图表

全库通用规则见 [上层 spec](../spec.md)；篇级规则见 [论文 spec](../spec.md)。

本目录 21 个文件：11 张手工裁切的矢量图（fig1–fig11）与 10 张 PDF 内嵌位图（page-*）。裁切坐标已登记在 `extraction.json` 的 `figure_requests`，重抽时必须照抄全部 `--figure` 参数。

## 图表清单（裁切图）

| 文件 | 图号 | PDF 页 | 归属章节 | 内容 |
|---|---|---|---|---|
| fig1-prediction-different-models.png | Figure 1 | 2 | introduction | 同一对抗样本在 Inc-v3、ViT 等模型上的 top-5 预测差异（Table I 为对应表） |
| fig2-random-pixel-block.png | Figure 2 | 3 | method | 随机像素块在各模型上的预测置信度分布（Table II 为对应表） |
| fig3-mechanism-part1.png | Figure 3 | 4 | method | Part I 机制示意 (a)(b)(c)：x′ 靠近他类边界、跨原类边界、随机标签帮其进入多类区域 |
| fig4-mapping-relationships.png | Figure 4 | 4 | method | n 个像素块与 z 个随机标签的三种映射 (a) one-to-N (b) one-to-one (c) N-to-N |
| fig5-globally-far-from-boundary.png | Figure 5 | 4 | method | 非线性边界下远离原类边界的几何示意；此图由矢量框图 + 位图背景组合，需整体裁切 |
| fig6-ablation.png | Figure 6 | 8 | experiment | 五参数消融 (a) n (b) z (c) ζ (d) β (e) γ 的 ASR 曲线 |
| fig7-random-pixel-blocks.png | Figure 7 | 10 | experiment | 四种 patch size 的随机像素块示例（1×1、4×4、8×8、16×16） |
| fig8-patch-size-foolmix13.png | Figure 8 | 11 | experiment | Foolmix13 在不同 patch size 下的 ASR（4 子图：Inc-v3 / RN101 / MN-v3 / RegN） |
| fig9-patch-size-foolmix31.png | Figure 9 | 11 | experiment | Foolmix31 在不同 patch size 下的 ASR（4 子图） |
| fig10-topk-performance.png | Figure 10 | 11 | experiment | Foolmix 在 Inc-v3 上不同 top-k 设置（k=0..10、K−1）对 11 个目标模型的 ASR |
| fig11-visualization.png | Figure 11 | 13 | experiment | ODIM、Admix、Foolmix13、Foolmix31 生成的四组对抗样本可视化（共 8 组干净/对抗图） |

## 内嵌位图（page-*）

- `page-02-image-01.png`、`page-03-image-01.png`：Fig.1/Fig.2 中用到的对抗样本/像素块局部，随 PDF 嵌入，单独引用意义有限；
- `page-04-image-01.png`：Fig.5 的等高线背景层（与矢量框/文字合成完整 Fig.5，完整图看 fig5）；
- `page-10-image-01.png`：Fig.7 的像素块原始位图（caption 不在图内，完整图看 fig7）；
- `page-13-image-01.png`：Fig.11 的对抗样本拼图原始位图（caption 不在图内，完整图看 fig11）；
- `page-15-image-01.png`–`page-15-image-05.png`：第 15 页作者照片（与论文内容无关，由嵌入图提取自动归档；不用于任何证据）。

Table I–XIII 不是图片：Table I/II 等是页面上的文本/图形排版，抽取块中已含对应文字（Table III–XIII 的数值表格在文本层中不可直接读出，需回 PDF 目视）。

## R4 归属

只放从 `paper.pdf` 裁切或抽取的图像对象；正文表格不另存为图片。裁切图与嵌入位图都来自同一份 PDF，不是独立数据源。

## R2 不算证据

1. **Fig.6/8/9/10 的曲线只能看趋势**：数值以图内柱/线读不精确；引用 ASR 以 Table III–X 的表格为准，不按图目测。
2. **Fig.1/2/11 是单样本或定性示意**：不能当迁移性统计证据；Fig.5 是机制示意，不是实测边界距离。
3. **作者照片（page-15-*）不是论文内容**，不得进入证据链。
4. **完整图与嵌入局部重复**：fig5/fig7/fig11 已包含对应 page-* 局部，引用完整图号时用 fig*，不要把局部当第二版本。

## R5 禁止

1. **重抽时省略 `--figure`**：会让 11 张裁切图回退为 0，assets 只剩嵌入位图。
2. **手改裁切 PNG 或搬动文件**：重抽用 `wiki.py extract`，坐标以 `extraction.json` 为准。
3. **把表格另裁成图片**：Table I–XIII 已属章节页原文块，另存图片会造出第二版本。
4. **删除嵌入位图做「去重」**：page-* 是 PDF 的嵌入事实，提取器会再生；保留局部与裁切图的对应关系，不在 assets 里手工合并。
