---
type: Input transformation-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-05T08:07:12+00:00'
paper_title: 基于 ViT 的高迁移性黑盒对抗样本生成
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract: Transfer-based adversarial attacks against convolutional neural networks (CNNs) exploit the
observation that models trained on the same task often share similar decision boundaries, crafting examples on
a substitute model that transfer to a target.  However, due to architectural differences, existing methods
struggle to achieve cross-architecture transfer.  To address this, we propose the OptiEncode, a Vision
Transformer (ViT)–based method for generating high-transferability black-box adversarial examples.  Leverag⁃
ing ViT's strong capability to localize salient features, OptiEncode uses Grad-CAM to identify cross-
architecture consensus regions and Sobel to extract architecture-agnostic high-frequency structures, and then
injects perturbations only on their intersection to enhance transferability.  Unlike SE, PNA, and FPR, which
doi: 10. 19665/j. issn1001-2400. 20260402
收稿日期：2025-09-12    网络出版日期：2026-04-09
基金项目：云 南 省 科 技 计 划 项 目 云 南 省 大 数 据 技 术 及 应 用 创 新 中 心 资 助 (202605AK340003)；云 南 省 重 大 科 技 专 项 计 划
(202502AD080008)；云南省新型研发机构培育对象项目 (202404BQ040148)
作者简介：康行铠（2000—），男，北京理工大学博士研究生，E-mail：xingkaik@bit. edu. cn
周慧鹏（1998—），男，北京理工大学硕士研究生，E-mail：huipengz@qq. com
王亚杰（1993—），男，副教授，E-mail：wangyajie19@bit. edu. cn
祝烈煌（1976—），男，教授，E-mai：liehuangz@bit. edu. cn
通信作者：刘洪毅（1996—），男，助理研究员，E-mail：liu. hongyi@bit. edu. cn
网络出版地址：https://doi. org/10. 19665/j. issn1001-2400. 20260402
康行铠等：基于 ViT 的高迁移性黑盒对抗样本生成第 3 期
primarily modify the model internals, the OptiEncode explicitly aligns cross-architecture shared features in the
input space, thus making it orthogonal and stackable with those approaches.  Evaluations on black-box targets
across diverse architectures (ViT, CNN, and MLP) show that the OptiEncode improves ViT-to-ViT transfer
by about 10% on average and achieves up to 15% gains in cross-architecture settings (e. g. , ViT→CNN).
These results indicate that explicitly aligning the "consensus regions ∩ high-frequency structures" in the input
space effectively narrows the cross-architecture transfer gap and offers a reusable, complementary path for
improving the practicality of black-box transfer attacks.
Key Words: adversarial example; transferability; black-box attacks; deep learning
```

<!-- pdf-extraction:end -->
