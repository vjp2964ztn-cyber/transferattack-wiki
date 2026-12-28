---
type: Ensemble-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Ensemble Diversity Facilitates Adversarial Transferability
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/CVPR2024/html/Tang_Ensemble_Diversity_Facilitates_Adversarial_Transferability_CVPR_2024_paper.html
  title: Ensemble Diversity Facilitates Adversarial Transferability
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1. Introduction
It is acknowledged that CNNs are susceptible to adversar-
ial attacks involving imperceptible perturbations [1, 11]. A
plethora of studies [4, 37, 38, 49] suggests that the gen-
erated adversarial examples exhibit cross-model transfer-
ability, thus enhancing black-box attacks. Furthermore,
these adversarial examples play a pivotal role in bolster-
ing the robustness of CNNs as evidenced by improvements
*Corresponding author. This work was supported part by the Na-
tional Natural Science Foundation of China (U20B2063, 62306065, and
62220106008), part by Sichuan Science and Technology Program, China
(2023YFG0289), and also part by the Guangdong Basic and Applied Basic
Research Foundation (2022A1515110576, 2023A1515140104).
SVRE (CVPR’22) AdaEA (ICCV’23) SMER (Ours)
(a)
Single-step
perturbed image
Transferable
adversarial example
Attack direction Attack direction from different models
SVRG
m1 m2
Boundary
Targeted
boundary
m3
s
s+1
m1 m2
m3
Boundary
Targeted
boundary
Adapt
Boundary
Targeted
boundary
ω1m1
ω2m2 ω3m3
Optimal
direction
s+1
s
s
s+1
s+2
s+3
73.1 73.3
90.5
41.0 43.0
74.4 74.2 73.6
91.7
31.6 31.9
56.3
Only CNNs Mix
Average ASR (%)
CNN ViT
SVRE
AdaEA
SMER (Ours)
(Victims)
Ensemble:
(b) Average ASR (%)
Figure 1. (a) The optimal direction search of SVRE, AdaEA and
SMER. Existing approaches primarily focus on reducing ensem-
ble diversity, whereas diversity plays a crucial role in enhancing
transferability in our proposal. It is worth noting that for better
clariﬁcation, our SMER incorporates three iterative perturbation
steps, ranging from s + 1 to s + 3, whereas the others employ only
a single iterative step. (b) The average attack performance, based
on TI-DIM, of existing ensemble-based strategies sharply declines
under heterogeneous conditions.
in error-tolerant rates [5, 31] and aiding other applications
[39–41]. Additionally, the rise in popularity of ViTs [3]
has spurred corresponding investigations into adversarial
robustness [6, 26–28, 42]. A diverse array of technical ap-
proaches has been developed to achieve black-box adver-
sarial attacks. Early methods primarily rely on gradient-
based optimization techniques [11, 16]. Subsequent ad-
vancements [8–10, 20] elevate the potency of the attacks
to a higher level.
Ensemble-based strategies [21, 22, 36] are pragmatic to
integrate different models, albeit simply average the fusion.
The advantages of ensemble-based methods over typical
This CVPR paper is the Open Access version, provided by the Computer Vision Foundation.
Except for this watermark, it is identical to the accepted version;
the final published version of the proceedings is available on IEEE Xplore.
24377
f1 f2 …fM
Ensemble Models
Init internal
loops K
δk
model action ξ
Reward
Calculator
ω1 ω2 … ωM
Generate
Minimize
Loss
Update
Relocate
weights
k+1
Transform
Update: ωm ← ωm – m
t
t+1
x
Init
iterations T
Stochastic Mini-batch Perturbing
Ensemble Reweighing
δ δOurs
δSVRE
||δ||∞< ε
Unsuccess success
Eq 3
Eq 7
Eq 6
Figure 2. The diagram illustrates the procedure of our method attacking a benign image x. (Left) There is an ensemble set {f } and its
corresponding weights set {ω}. In each internal loop, the perturbation δk is maximized under the currently stochastically selected model
fξk . To leverage the contributions between models, we bring the reward of reinforcement learning to update the weights ω by optimizer
with transformed reward. (Right) The graph illustrates the internal perturbation search process. δSVRE and δOurs denote the perturbation
of SVRE and our algorithm respectively, while the redder color indicates the lower loss. The optimization is accelerated by the variant
gradient along the bound in limited searches.
gradient-based approaches lie in two key factors: (1) They
can be combined with advanced gradient-based methods,
e.g. translation-invariant method (TIM) [11], (2) They har-
ness the strengths from diverse surrogate models. Typically,
ensemble-based methods focus on leveraging the latter ad-
vantage, exploring how to integrate surrogate models to pro-
duce adversarial examples with high transferability. As de-
picted in Figure 1 (a), Stochastic Variance Reduced Ensem-
ble Adversarial Attack (SVRE) [45] incorporates the opti-
mization of Stochastic Variance Reduced Gradient (SVRG)
[18] to reduce the diversity of generated perturbations from
distinct models. Similarly, Adaptive Model Ensemble Ad-
versarial Attack (AdaEA) [6] introduces a discrepancy ra-
tio and utilizes a disparity-reduced ﬁlter to fuse ensemble
outputs with reduced diversity. SVRE and AdaEA aim to
update iterative perturbations using SVRG and adaptation
techniques, respectively, to optimize ensemble average gra-
dients. Consequently, optimization in each step across the
entire ensemble can be viewed as a batch operation.
It is noteworthy that attacks can be categorized into three
types: 1) homogeneous attacks based on homogeneous
ensemble, e.g. from only CNNs ensemble to CNN victims,
2) heterogeneous attacks based on homogeneous ensem-
ble, e.g. from only CNNs ensemble to ViT victims, 3) het-
erogeneous ensemble, i.e. Mix ensemble. Existing meth-
ods manually decrease the discrepancy of generated pertur-
bation between surrogates on the iterative batch-like opti-
mization and obtain a satisfactory ASR in homogeneous at-
tacks. However, ASR drops signiﬁcantly in both heteroge-
neous attacks and ensemble scenarios. Thus, strategies for
mitigating diversity may compromise individual superior-
ity in either heterogeneous attacks or ensemble settings. It
is worth considering allowing individual models more free-
dom, which may further enhance the versatility of black-
box attacks in both heterogeneous attacks and ensembles.
In contrast to existing methods [6, 45], we refrain from
constraining the diversity of generated perturbations across
different surrogates, a challenging task given the variability
in architectures. Instead, we advocate for producing adver-
sarial examples from individual models independently, akin
to mini-batch optimization for iterative perturbations as il-
lustrated in Figure 1 (a). Additionally, we note that each
individual surrogate impacts black-box results differently.
Therefore, to further tailor the individuality between surro-
gates, we propose reweighing ensemble weights using rein-
forcement learning, aiming to maximize attack loss and de-
termine the optimal direction. Consequently, the iteratively
generated adversarial perturbation is designed to maximize
the attack loss for the current surrogate.
The summary of our contributions is as follows:
• We introduce a novel stochastic mini-batch black-box
attack with ensemble reweighing using reinforcement
learning. Unlike conventional approaches, our method
embraces the unconstrained diversity of generated pertur-
bations, as illustrated on the left side of Figure 2.
• To enhance the inﬂuence of diversity, we propose stochas-
tic mini-batch perturbation to generate adversarial exam-
ples from each individual surrogate in the current itera-
tion. Furthermore, to differentiate the diversity within
the ensemble, we introduce ensemble reweighing to ad-
just ensemble weights using reinforcement learning.
• SMER serves as a plug-and-play method, offering conve-
nience in integrating with multiple ensemble surrogates
across various basic attacks. Extensive experiments vali-
date the high effectiveness and superior transferability of
our generated adversarial examples in black-box settings.
24378
```

## 原文图表

![page-02-image-01.png · PDF 第 2 页](assets/page-02-image-01.png)
![page-02-image-02.png · PDF 第 2 页](assets/page-02-image-02.png)
![page-02-image-03.png · PDF 第 2 页](assets/page-02-image-03.png)

<!-- pdf-extraction:end -->
