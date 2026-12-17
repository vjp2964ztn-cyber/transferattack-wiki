---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2304.13410v3
  title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1 Introduction
Adversarial examples can be crafted without getting access to essential information (e.g., architecture
and parameters) of the victim models [34]. Due to their applicability of assessing AI safety in many
real-world deployment environments, recent years have witnessed a steady increase in the study of
black-box adversarial examples [29, 4, 11, 46, 8, 16]. A considerable proportion of black-box attacks
rely on transferability of adversarial examples, i.e., a phenomenon where adversarial examples crafted
targeting a white-box substitute model can also fool unknown victims with a moderate success rate.
Despite being crucial to many attacks, the adversarial transferability has not been fathomed out. Some
work attempts to regulate the intermediate-level perturbation (discrepancy between the intermediate-
level representation of adversarial examples and that of benign examples) to show a large magnitude
and align with an directional guided that can effectively maximize the prediction loss of a model [20,
26, 43, 52]. To achieve this, they choose to maximize the scalar projection of the intermediate-level
perturbation onto a directional guide. The determination of the directional guide of such methods
are various, and each was well-motivated. Though effective, such an objective inevitably deviates
the intermediate-level perturbation from the well-motivated directional guide (as will be discussed
in Section 3.1), and it may deteriorate the attack performance on the substitute model and lead to
sub-optimal transferability despite showing a large perturbation magnitude in the middle layer.
In this paper, we propose a method that encourages the intermediate-level perturbation to possess a
greater magnitude than a directional guide by its nature and to be in the same adversarial direction
as that of the guide. This is achieved by introducing intermediate-level perturbation decay (ILPD)
∗Yiwen Guo and Wangmeng Zuo lead the project. Correspondence to: Wangmeng Zuo (wmzuo@hit.edu.cn).
37th Conference on Neural Information Processing Systems (NeurIPS 2023).
arXiv:2304.13410v3  [cs.LG]  2 Nov 2023
in a single stage of optimization. Extensive experiments were conducted to show that our ILPD
outperforms existing state-of-the-arts by large margins in attacking various victim models on CIFAR-
10 and ImageNet. Moreover, such a method can further be readily integrated into a variety of existing
transfer-based attacks.
```

<!-- pdf-extraction:end -->
