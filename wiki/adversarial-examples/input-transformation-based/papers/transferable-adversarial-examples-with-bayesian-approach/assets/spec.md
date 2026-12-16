---
type: Spec
title: assets · 本层规则
description: 本篇 11 张内嵌图的归属与用途；全部是示意/个案图，数值证据在文本表格里。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-16T18:33:00+08:00
review_after: 2027-06-16
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)；目录归属见 [上层 spec](../spec.md)。

## R4 归属

本篇 11 张图全部是 PDF 内嵌位图，无矢量裁切图。按 manifest 的 `section` 归属：

- `method`：page-04 的 4 张——Figure 1（BayAtk 概览，PDF 第 4 页）、Figure 2 的三栏（原图 / ResNet50 敏感度热图 / DenseNet121 敏感度热图，PDF 第 4 页）；属方法示意。
- `experiment`：page-10 的 3 张（Figure 3，三个成功攻击样例 + Google Top-5，PDF 第 10 页）、page-11 的 1 张（Figure 4，ASR/运行时间对迭代数曲线，PDF 第 11 页）。
- `section: null` 的 3 张（page-12-image-01/02/03，Figure 5 的 Claude3 对抗样本，PDF 第 12 页）：因第 12 页同属 experiment 与 conclusion 两章，脚本不自动归属；译本里放入 experiment 章节的 §5，与 Figure 5 正文一致。

数值证据（Table 1–10）全在 `method.md` / `experiment.md` 的文本块里，不在这些图片中。

## R2 不算证据

1. **Figure 3 / Figure 5 个案**：单张攻击成功照片与模型回复不是成功率，不能据此判「可迁移」。
2. **Figure 2 热图**：作者用梯度绝对值之和显示模型特有特征位置不同，是定性示意，不是「破坏更均衡」的度量；度量在 Table 8。
3. **Figure 4 曲线**：效率曲线用 Res-18 代理、batch 64、10 次平均，与主表 Res-152 设置不同，不能与主表 ASR 直接对照。

## R5 禁止

1. **把 null 归属的图当无主附件删掉**：Figure 5 三图须在 experiment 译本中按 §5 顺序嵌入。
2. **从图片里抄数字**：Table 1 等表格以文本块为准；图片模糊时回看 PDF，不据低清缩略图改数。
3. **改图片文件**：图为原始内嵌位图，只能由 `wiki.py extract` 重抽覆盖。
