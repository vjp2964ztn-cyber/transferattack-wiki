---
type: Gradient-based
title: Related Work
description: 相关工作与贡献：输入/梯度、代理集成适配、对抗鲁棒性中的双层优化三条线索；BMAT 定位为最早把双层极小极大系统用于迁移黑盒攻击之一。

status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-21T07:23:46+00:00'
paper_title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
section: related-work
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2608.11815v1
  title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
these interacting factors to enhance transferability in a principled manner?
1.1 Contributions
To bridge these gaps, we formalize the above hierarchical dependencies in a
unified Bilevel-Minimax optimization framework, casting the ternary interac-
tions of transfer attacks into a mathematically principled formulation. BMAT
(Bilevel-Minimax Adversarial Transfer) formulates transfer attacks as a
bilevel-with-minimax problem: the inner minimax jointly adapts the perturba-
tion and the surrogate’s soft weights (one backward pass) to surface robust,
transferable gradients, while the outer level learns an IP using a conjugate-
gradient hypergradient that avoids unrolling. Algorithmically, we design a tai-
lored bottom-up solver, where Soft Weight Modulator (SWM) performs single-
step joint updates of perturbations and soft surrogate weights, and Implicit
Gradient Approximator (IGA) refines IP using implicit feedback without incur-
ring the overhead of nested gradient computations. Theoretically, we analyze
the joint optimization dynamics of the regularized BMAT solver, offering insights
into its stability and descent behavior. Fig. 1 shows BMAT consistently boosts
AE transferability across attackers in classification and segmentation. The main
contributions are summarized as follows:
– Formulation. BMAT casts transfer attacks into a unified Bilevel-Minimax
framework that explicitly couples the initialization, perturbation, and surro-
gate, thereby enabling hierarchical dynamic coordination.
– Algorithm.Ourbottom-upsolverorchestratesaSWMforcross-architecture
generalization and an IGA for adaptive initialization guidance, enabling ef-
ficient trajectory seeding and warm-started fast transfer.
– Analysis. We provide a stability-oriented analysis of the regularized bilevel-
minimax solver, characterizing the joint optimization dynamics of these cou-
pled variables.
– Experiments. Evaluations cross 30+ victim models and 2 tasks (classifi-
cation and segmentation) show that BMAT consistently improves both intra-
and cross-architecture transferability.
2 Related Work
Input- and Gradient-based Transfer Attacks. Most transfer attacks op-
erate on a fixed surrogate and improve transferability by reshaping gradients
and/or transforming the input during iteration [25,40,60]. Momentum-based
methods such as MI [12], NI [41], and VMI [73] stabilize trajectories by accu-
mulating or reweighting historical gradients. In parallel, input-transformation
techniques, including DI [80], TI [13], SI [41], and Admix [74], inject diver-
sity via random resizing, padding, translation, or patch mixing to reduce over-
fitting [84]. Objective-level designs further encode architectural or task priors,
4 Y. Liu et al.
“Adaptive Initialization Guidance’’
…
φ0
Surrogate
Implicit Gradient Approximator
Soft Weight Modulator
“Cross-Architecture Generalization’’
Universal
Features
Steeper Flattened
Pseudo-
Surrogate
Learned IP
Fast
Transfer
Unknown Victim
…
“Hierarchical Dynamic Coordination’’
Bilevel-Minimax Modeling
Adversarial
Perturbation
Initialization
Perturbation
Optima
f:=−Ls(Φ,Sω;Di)−τR(Sω;Di)
Warm-Start
Trajectory
Seeding
Ternary
CouplingInteraction
Surrogate
Parameter
Single-Pass Co-Update
Fig.2: BMAT pipeline. Left: Bilevel-Minimax formulation illustrating the ternary
coupling interaction across three variables. Top: Overall data flow and supervision
in BMAT. Middle: SWM showing inner-loop single-pass co-update of perturbation and
soft surrogate weights to obtain cross-architecture gradients. Right: IGA depicting
hypergradient calculation of IP using Fletcher-Reeves Conjugation.
e.g., SGM [77] and Ghost [39] for classification [7,27,61,79], and SegPGD [26]
or CosPGD [1] for dense prediction. Recent work such as RAP [63] encourages
flatter loss landscapes via repeated explicit maximization, but remains within a
single-level minimax framework. Summary. Despite their strong empirical per-
formance, these attacks still treat the surrogate and initialization as fixed design
choices and optimize only the perturbation in a single-level manner, lacking a
principled formulation of why and how perturbations transfer across models.
Surrogate Ensembles and Adaptation. A complementary thread manipu-
lates the surrogate side via ensembles or adaptive modeling. Ensemble-based at-
tacks aggregate gradients from multiple architectures to reduce model bias [6,37],
and dynamic reweighting further stabilizes multi-model signals [3]. Beyond en-
sembling, GFCS [54] exploits co-image sampling, undertrained surrogates flat-
ten loss landscapes [56], DRA [91] regularizes perturbations distributionally, and
FAUG [71] augments surrogate features. Meta-learning strategies [17,85] learn
cross-model update rules but usually rely on surrogate ensembles or tailored
training pipelines. BETAK [51] introduces ensemble-guided initialization learn-
ing, yet still lacks a unified optimization formulation. Summary. While these
methods emphasize the surrogate as a key component, surrogate adaptation is
usually decoupled from perturbation generation and initialization, or achieved
at high cost via large ensembles.
Bilevel Optimization in Adversarial Robustness. Bilevel optimization [45,
47,48,57] provides a principled framework for hierarchical learning [18,23,33].
A prominent line reformulates adversarial training as a bilevel problem, where
the inner problem minimizes perturbed-data loss and the outer problem updates
model parameters for robustness, leading to more stable and efficient training
schemes[16,21,46,87].Beyondadversarialtraining,bilevelformulationshavealso
Bilevel-Minimax Adversarial Transfer 5
been used to tune robustness-related hyperparameters [55] and adaptive attack
budgets [38]. Positioning. In contrast, our work is, to our knowledge, among the
first to systematically apply a Bilevel-Minimax formulation to transfer-based
black-box attacks, explicitly coupling three variables within a single optimization
scheme rather than treating them as fixed or independent components.
```

## 原文图表

![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-04-image-13.png · PDF 第 4 页](assets/page-04-image-13.png)
![page-04-image-22.png · PDF 第 4 页](assets/page-04-image-22.png)
![page-04-image-24.png · PDF 第 4 页](assets/page-04-image-24.png)
![page-04-image-26.png · PDF 第 4 页](assets/page-04-image-26.png)
![page-04-image-27.png · PDF 第 4 页](assets/page-04-image-27.png)
![page-04-image-29.png · PDF 第 4 页](assets/page-04-image-29.png)
![page-04-image-32.png · PDF 第 4 页](assets/page-04-image-32.png)
![page-04-image-33.png · PDF 第 4 页](assets/page-04-image-33.png)
![page-04-image-34.png · PDF 第 4 页](assets/page-04-image-34.png)
![page-04-image-35.png · PDF 第 4 页](assets/page-04-image-35.png)
![page-04-image-37.png · PDF 第 4 页](assets/page-04-image-37.png)
![page-04-image-39.png · PDF 第 4 页](assets/page-04-image-39.png)
![page-04-image-40.png · PDF 第 4 页](assets/page-04-image-40.png)
![page-04-image-41.png · PDF 第 4 页](assets/page-04-image-41.png)
![page-04-image-42.png · PDF 第 4 页](assets/page-04-image-42.png)
![page-04-image-43.png · PDF 第 4 页](assets/page-04-image-43.png)
![page-04-image-46.png · PDF 第 4 页](assets/page-04-image-46.png)
![page-04-image-47.png · PDF 第 4 页](assets/page-04-image-47.png)
![page-04-image-48.png · PDF 第 4 页](assets/page-04-image-48.png)
![page-04-image-59.png · PDF 第 4 页](assets/page-04-image-59.png)
![page-04-image-65.png · PDF 第 4 页](assets/page-04-image-65.png)
![page-04-image-66.png · PDF 第 4 页](assets/page-04-image-66.png)
![page-04-image-67.png · PDF 第 4 页](assets/page-04-image-67.png)
![page-04-image-68.png · PDF 第 4 页](assets/page-04-image-68.png)
![page-04-image-70.png · PDF 第 4 页](assets/page-04-image-70.png)
![page-04-image-73.png · PDF 第 4 页](assets/page-04-image-73.png)
![page-04-image-74.png · PDF 第 4 页](assets/page-04-image-74.png)
![page-04-image-78.png · PDF 第 4 页](assets/page-04-image-78.png)
![page-04-image-79.png · PDF 第 4 页](assets/page-04-image-79.png)
![page-04-image-82.png · PDF 第 4 页](assets/page-04-image-82.png)
![page-04-image-83.png · PDF 第 4 页](assets/page-04-image-83.png)
![page-04-image-84.png · PDF 第 4 页](assets/page-04-image-84.png)
![page-04-image-85.png · PDF 第 4 页](assets/page-04-image-85.png)
![page-04-image-86.png · PDF 第 4 页](assets/page-04-image-86.png)
![page-04-image-87.png · PDF 第 4 页](assets/page-04-image-87.png)
![page-04-image-95.png · PDF 第 4 页](assets/page-04-image-95.png)
![page-04-image-99.png · PDF 第 4 页](assets/page-04-image-99.png)
![page-04-image-105.png · PDF 第 4 页](assets/page-04-image-105.png)
![page-04-image-106.png · PDF 第 4 页](assets/page-04-image-106.png)
![page-04-image-108.png · PDF 第 4 页](assets/page-04-image-108.png)
![page-04-image-109.png · PDF 第 4 页](assets/page-04-image-109.png)
![page-04-image-114.png · PDF 第 4 页](assets/page-04-image-114.png)

<!-- pdf-extraction:end -->
