---
type: Input transformation-based
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-05T08:07:12+00:00'
paper_title: 基于 ViT 的高迁移性黑盒对抗样本生成
section: conclusion
resource: paper.pdf#page=14
sources:
- id: pdf
  resource: paper.pdf#page=14
  title: 原始 PDF
related:
- experiment.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=14)

<!-- pdf-extraction:start -->

## 原文

```text
5　结束语
文中围绕黑盒场景下对抗样本迁移性不足的问题，提出了面向跨架构模型的输入侧扰动编码策略
OptiEncode。该方法利用 ViT 的注意力机制定位判别性区域，将 Grad-CAM 得到的跨架构共识区域与 Sobel
提取的高频边缘相结合，在“共识∩高频”的关键区域内集中施加扰动，并丢弃非关键图像块，以减弱对特定
架构归纳偏置的依赖。实验结果表明，在以多种 ViT 作为替代模型、面向未知 CNN/MLP 等架构的黑盒攻
击中，OptiEncode 在不增大最大扰动幅度的前提下，能够稳定提升多种梯度攻击基线的迁移成功率，并且与
SE、PNA、FPR 等模型内部改造方法叠加时仍具有增益，验证了其作为输入侧通用插件的有效性。未来工
作将进一步在更多数据集和视觉任务上评估 OptiEncode 的适用性，并从理论上刻画跨架构共识区域与特征
迁移性之间的关系。
```

<!-- pdf-extraction:end -->
