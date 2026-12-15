# Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability

> 本层规则：[spec.md](spec.md)；未写明的条款继承上层。

ICML 2025。指出既有特征级攻击的多次像素扰动等价于沿特征重要性方向的一次特征扰动，遂把优化变量搬到第 k 层特征图（T=3、λ=10⁵、BFA 重要性），再反演回像素。常规训练黑盒均值 94.0%（BFA 91.6），防御 62.6%（+7.0），ViT 74.9%（+15.7）。

论文类型为 `Advanced objective`。章节条目标明 PDF 起始页，图表附件可单独查看。

## 目录

* [原文图表与附件](assets/index.md) - 单独查看论文图表与补充文件。

## 速览

* [论文速览](digest.md) - 先读这一页：主张、设定、关键数字、局限与待核。

## 原文

* [原始 PDF](paper.pdf) - 归档全文与原始图表。
* [PDF 提取清单](extraction.json) - 逐节页行范围和图表来源。

## 章节

* [Abstract](abstract.md) - PDF 第 1 页起。
* [Introduction](introduction.md) - PDF 第 1 页起。Introduction 的 PDF 定位与阅读记录。
* [Related Work](related-work.md) - PDF 第 3 页起。Related Work 的 PDF 定位与阅读记录。
* [Method](method.md) - PDF 第 4 页起。Method 的 PDF 定位与阅读记录。
* [Experiment](experiment.md) - PDF 第 6 页起。Experiment 的 PDF 定位与阅读记录。
* [Acknowledge](acknowledge.md) - PDF 第 9 页起。Acknowledge 的 PDF 定位与阅读记录。
* [Conclusion](conclusion.md) - PDF 第 9 页起。Conclusion 的 PDF 定位与阅读记录。
* [Reference](reference.md) - PDF 第 9 页起。Reference 的 PDF 定位与阅读记录。
