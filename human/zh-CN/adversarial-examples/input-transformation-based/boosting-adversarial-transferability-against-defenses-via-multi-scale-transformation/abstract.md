# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf#page=1)

对抗样本的迁移性对深度神经网络构成显著的安全挑战——攻击者可以在对目标模型一无所知的情况下发起攻击。本文提出一种新的分段高斯金字塔（Segmented Gaussian Pyramid，SGP）攻击方法，用以提升迁移性，尤其是针对防御模型的迁移性。与现有普遍关注单尺度图像的方法不同，我们的方法用高斯滤波与三种下采样构造一系列多尺度样本；随后分别计算损失函数对每个尺度的梯度，取平均来确定对抗扰动。所提出的 SGP 可以看作一种可扩展性很强的输入变换，能方便地集成进大多数现有对抗攻击。大量实验表明，与最先进的方法相比，SGP 显著提升了对黑盒防御模型的攻击成功率，仅凭迁移性就把平均攻击成功率提高了 2.3% 至 32.6%。

**关键词**：对抗样本；迁移性；多尺度变换

**译注**：「2.3% 至 32.6%」这个区间与正文表 1 的逐格复核不完全吻合——Inc-v4 代理对 Admix 只有 +1.2 点，低于 2.3。作者未说明统计口径，引用时建议标明是原文表述。
