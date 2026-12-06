---
type: Advanced objective
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T07:02:45+00:00'
paper_title: Improving the transferability of adversarial examples through black-box feature attacks
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://doi.org/10.1016/j.neucom.2024.127863
  title: Improving the transferability of adversarial examples through black-box feature attacks
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
A B S T R A C T
Deep neural networks (DNNs) are vulnerable and susceptible to imperceptible perturbations. Adversarial
examples become more and more popular. Black-box attacks are considered to be the most realistic scenario.
Currently, transfer-based black-box attacks show excellent performance. However, transfer-based black-box
attacks all require an agent model of the attack, which we call the source model. This leads to the existing
transfer-based attacks limited by the features focused on the source model, which creates a bottleneck in
improving the transferability of adversarial examples. In order to solve this problem, we propose an attack
that mainly targets features that are insensitive to the source model, which we call the black-box feature
attack. Specifically, we categorize the features of the image into white-box features and black-box features.
The white-box features are source model-sensitive features and the black-box features are source model
insensitive features. White-box features are only specific to the source model, while black-box features are more
generalized for unknown models. By destroying the image white-box features, the fitted image is obtained and
the model intermediate layer feature map is extracted. Afterward, the fitting gradient is found for the fitted
images with different fitting degrees. We construct loss functions based on the obtained fitting gradients and
feature maps to guide the attacks to better destroy the black-box features of the images. Extensive experiments
demonstrate that our methods have higher transferability compared to state-of-the-art methods, which achieve
more than 90% of transferability under the normal model. It is also significantly better than other methods
on adversarially trained models. Even in the white-box setting, our attack has the best performance.
```

<!-- pdf-extraction:end -->
