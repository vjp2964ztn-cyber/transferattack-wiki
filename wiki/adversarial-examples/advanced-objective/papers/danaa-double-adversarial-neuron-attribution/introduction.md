---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T07:21:47+00:00'
paper_title: 'DANAA: Towards transferable attacks with double adversarial neuron attribution'
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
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
Deep neural networks (DNNs) have been used in a wide range of applications in
different fields, such as face recognition [6], voice recognition [1] and sentiment
analysis [30]. DNNs can also achieve state-of-the-art performance in tasks such
as security verification in unconstrained environments where very low false pos-
itive rate metrics are required [6]. However, deep learning models are shown to
be vulnerable to interference from adversarial samples. Attackers can manipu-
late the model outcome by deliberately adding the perturbations to the original
samples to attack the models [28].
In general, the current approaches to attack models can be categorised into
twotypes:white-boxattack[12]andblack-boxattack[22].Forwhite-boxattacks,
theattackerknowstherelevantparametersofthetargetmodelandcanformulate
arXiv:2310.10427v2  [cs.CV]  22 Oct 2023
2 Z. Jin et al.
the most suitable attack method. For black-box attacks, on the other hand,
the attacker does not have access to the model parameters. In terms of the
characteristics of the white-box and black-box attack methods, the black-box
attack provides the adversarial performance of the attacking samples, which
is useful for improving the robustness of deep learning models in real-world
scenarios. Specifically, the black-box attack methods have three types, including
query-based method [14], transfer-based method [8] and hybrid method [9].
The objective of the query-based method is to interrogate the model to ex-
tract pertinent input or output information, and subsequently utilize this limited
information to iteratively generate optimal adversarial samples. However, such
method is subject to restrictions imposed by access permissions and often re-
quire multiple queries to obtain excellent adversarial samples. The transfer-based
method aims to train and generate adversarial samples on a known-information
local surrogate model, which are then transferred and tested on the target
black-box model for the attack success rate. Compared to query-based meth-
ods, transfer-based methods do not require additional access to the model and
can bypass certain adversarial defense mechanisms aimed at queries. The hybrid
method combines the principles of query and transfer approaches. Although it
can achieve sufficiently high attack success rate, it also implies that it is sus-
ceptible to adversarial defense mechanisms targeting both queries and transfers.
Therefore, in this paper, we focus on transfer-based method.
Asacommonapproachoftransfer-basedattack,feature-levelattackattempts
to maximise the internal feature loss by attacking intermediate layers’ features
to improve the transferability of the attack [32]. The aim is to increase the weight
of negative features in the middle layer of the model while decreasing the weight
of positive features. More negative features will be retained to assist the diver-
sion of the model’s predictions. However, it is still challenging to harmoniously
differentiate the middle-level features via feature-level attack method, which is
also prone to its local optimum [32]. Moreover, it is well-known that the effec-
tiveness of transfer-based black-box attacks is influenced by the overfitting on
surrogate models and specific adversarial defenses. To address these challenges,
we propose to utilise the information of neuron importance estimation for the
middle layer to identify the adversarial features more accurately. In addition, we
also evaluate the transferability of our proposed method on adversarially trained
models, which will be specifically discussed in Section 4. The results demonstrate
that our method achieves favorable attack success rates even on target models
protected by adversarial defenses.
To obtain adversarial samples with higher transferability, this paper presents
a double adversarial neuron attribution attack (DANAA). DANAA method at-
tributes the model outputs to the middle layer neurons, thus measuring indi-
vidual neuron weights and retaining features that are more important towards
transferability. We use adversarial non-linear path selection to enrich the attack-
ing points, which improves the attribution results. Extensive experiments on the
benchmarking datasets following the literature methods have been conducted.
The results show that, DANAA can achieve the best performance for the adver-
Towards transferable attacks with double adversarial neuron attribution 3
sarial attacks. We anticipate this work will contribute to the attribution-based
neuron importance estimation and provides a novel approach for transfer-based
black-box attack. Our contributions are summarised as follows:
– We propose DANAA, an innovative method of non-linear gradient update
paths to achieve a more accurate neuron importance estimation, for a more
in-depth study of the route to attribution method.
– We present both theoretical and empirical investigation details for the attri-
butionalgorithminDANAA,whichisacorepartofthemethod,inSection3.
– Acomprehensivestatisticalanalysisisperformedbasedonourbenchmarking
experiments on different datasets and adversarial attacks. The results in
Section 4 demonstrates the state-of-the-art performance of DANAA method.
```

<!-- pdf-extraction:end -->
