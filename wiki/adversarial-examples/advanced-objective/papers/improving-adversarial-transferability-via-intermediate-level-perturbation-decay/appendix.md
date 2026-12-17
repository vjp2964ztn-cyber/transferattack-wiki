---
type: Advanced objective
title: Appendix
description: Appendix 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
section: appendix
resource: paper.pdf#page=13
sources:
- id: pdf
  resource: paper.pdf#page=13
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2304.13410v3
  title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=13)

<!-- pdf-extraction:start -->

## 原文

```text
A Experiment Results of Using Other Substitute Models
We compare our method with other intermediate-level attacks using various substitute model on
ImageNet. The comparison results are summarized in Table 5. Three vision transformers and one
multi-layer perceptron model are considered as the substitute models, including a ViT-B [13], a
DeiT-B [39], a Swin-B [30], and a MLP Mixer-B [38]. The victim models are the same as those in
Table 1. For ILPD, h is always split to be the first two blocks of these models and we fix 1/γ = 0.1.
For NAA and ILA++, we tested the results of all possible intermediate layer selections and report the
best results among them. The average success rates are compared as follows, and the victim models
are the same as those in Table 1 of our paper. Experiment results in the table show that our method
outperforms all these competitors by large margins.
Table 5: Transfer-based attack performance of using different substitute models on ImageNet. The
attacks are performed under the ℓ∞ constraint with ϵ = 8/255 in the untargeted setting. “Average” is
obtained on victim models different from the substitute model.
Substitute Method ResNet -50 ResNet -152 DenseNet -121 WRN -101 Inception v3 RepVGG -B1 VGG -19 Mixer -B ConvNeXt -B ViT -B DeiT -B Swin B BEiT -B Average
ViT-B
ILA++ 22.12% 17.44% 28.20% 21.28% 28.52% 29.30% 32.22% 47.06% 19.00% 97.22% 40.12% 29.50% 43.34% 29.84%
NAA 31.90% 27.64% 45.74% 35.36% 46.56% 44.98% 46.36% 58.32% 26.76% 94.58% 60.62% 40.52% 57.52% 43.52%
ILPD 34.96% 32.64% 43.78% 37.38% 44.02% 44.60% 44.36% 58.82% 36.38% 96.42% 61.92% 54.16% 66.54% 46.63%
DeiT-B
ILA++ 20.92% 14.40% 24.76% 18.60% 25.24% 29.46% 33.00% 33.94% 18.24% 27.22% 87.54% 18.38% 19.72% 23.66%
NAA 29.74% 25.04% 36.52% 30.26% 38.26% 39.18% 39.42% 45.78% 31.38% 39.42% 75.32% 31.54% 37.62% 35.35%
ILPD 40.14% 36.20% 42.02% 36.80% 40.82% 44.80% 43.76% 53.34% 45.68% 51.82% 81.74% 46.36% 49.64% 44.28%
Mixer-B
ILA++ 22.10% 14.46% 24.52% 19.08% 27.96% 25.48% 27.64% 96.64% 15.08% 22.76% 23.76% 12.68% 14.24% 20.81%
NAA 33.28% 23.24% 42.92% 28.86% 41.56% 41.48% 43.88% 92.62% 26.54% 42.76% 52.88% 24.64% 29.06% 35.93%
ILPD 39.84% 30.84% 42.56% 34.40% 41.88% 44.44% 42.56% 91.56% 40.80% 49.88% 58.26% 36.38% 38.74% 41.72%
Swin-B
ILA++ 12.68% 8.36% 13.44% 9.22% 14.30% 18.92% 22.78% 12.64% 19.84% 9.14% 7.64% 83.96% 9.80% 13.23%
NAA 16.36% 13.10% 22.72% 16.54% 22.90% 26.78% 28.84% 22.04% 28.80% 17.70% 19.94% 71.90% 21.16% 21.41%
ILPD 31.04% 27.44% 32.66% 25.88% 28.06% 43.08% 42.52% 32.06% 55.48% 40.14% 35.42% 89.56% 47.42% 36.77%
13
```

<!-- pdf-extraction:end -->
