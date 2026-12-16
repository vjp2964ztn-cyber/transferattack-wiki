---
type: Advanced objective
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Frame the adversary: a structure-aware attack methodology'
section: experiment
resource: paper.pdf#page=7
sources:
- id: pdf
  resource: paper.pdf#page=7
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2609.31128
  title: 'Frame the adversary: a structure-aware attack methodology'
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=7)

<!-- pdf-extraction:start -->

## 原文

```text
ImageNet CIFAR100
Attack Pretrained RobustBench Pretrained RobustBench
Proposed (spatial-frequency-based) 74.5 63.4 96.5 85.1
AutoAttack (spatial-based) 33.6 30.9 90.1 44.4
F-PGD (frequency-based) 32.8 32.1 74.2 46.0
Table 1: Average ASR (in %) across source-target model pairs, computed from the off-diagonal entries of the heatmaps of
Fig. 3. Bold letters indicate better cross-model transferability. Results support our methodological contribution: attacks
derived from a principled optimization framework, based on structured overcomplete transforms that align more naturally with
data geometry, can exploit shared model vulnerabilities more effectively than purely spatial-/frequency-based methods.
Due to (12) and (13), we can also write
δk+1 =
{ ~δk if ~δk ∈ CMD
(I + 2λℜ(MD ))−1 · ~δk if ~δk /∈ CMD , k = 0, . . . , K − 1, (14)
where ~δk = δk + γ(ℜ(MD ))−1 ˜gk · (√ (˜gk)T (ℜ(MD ))−1 ˜gk )−1/2 . The solution δopt = δK to (10)
is obtained after K ∈ N iterations of (12), and the adversarial image is xadv = x + δopt, appropriately
clipped to fall within [0, 1]. Overall, our proposed attack is given in Algorithm 1.
Why is Proposition 6 important? Our main result gives a convincing partial answer to (†) via the
induced geometry of CMD . By optimizing over CMD , we enable attacks to align with structured SF
components and exploit model sensitivities, while remaining distributed across correlated directions
through frame overcompleteness, thus avoiding overfitting to pixel-space features, and improving
both effectiveness on the source model and transferability to unseen models; we empirically validate
this in Section 5.2. The inherent overcompleteness of frames also suggests our framework could
generalize to other structured transform families, which we leave as future work (cf. Section 6).
5 Experiments
We complement our principled methodology for transform-based attacks with an empirical evaluation,
designed to assess its effectiveness and transferability in practice. Section 5.1 features representative
experimental settings across diverse pretrained and robust models, and standardized datasets; in
Section 5.2, we discuss corresponding results (and refer to Appendix C for more experimental details).
While not intended as an exhaustive benchmark, these experiments support our theoretical motivation
and lay the groundwork for broader empirical investigation (cf. Section 6).
5.1 Settings
Datasets, models & baselines. We evaluate our attack on 224 × 224 and 32 × 32 coloured images
from ImageNet [14] and CIFAR100 [23], respectively, on SotA standard pretrained [21, 41], and
on adversarially robust models taken from the standardized benchmark of RobustBench [12]. Both
datasets are typical benchmarks for studying robustness across different data resolutions and com-
plexities, and model families, making them suitable candidates for assessing the behavior of our
proposed methodology. We select RobustBench models having undergone both adversarial training
and more elaborate defenses, i.e., sparsity-promoting [1] and stochastic smoothing strategies [4], and
regularized adversarial training [3], as a means of examining the performance of our attack in more
advanced settings. We compare our attack to SotA baselines, being indicative of attack classes: the
spatial-based AutoAttack [11], and the frequency-based Fourier PGD (F-PGD) [43], both constrained
in the ℓ∞-norm ball. Since our attack results as a solution to a projection on CMD , we aim to see
how the structure induced by this closed-form solution relates to less structured attacks. For both
baselines, we set the best hyperparameters proposed by the associated papers.
Evaluation metrics & attack parameters. We examine varying attack levels ε, and measure attack
effectiveness via the common attack success rate (ASR), i.e., the rate of adversarial examples that
successfully fooled the model; the higher the ASR, the more vulnerable a model is. We examine
visual quality via the standard structural similarity index measure (SSIM) [37], ranging in [0, 1]; the
higher the SSIM, the better the visual quality is. The perturbation set CMD of (11) is an ellipsoid, not
a ball. To enable a fair baseline comparison, a common practice hinges on comparing volumes of
perturbation sets [2], i.e., we require the ball volume (controlled by ε) to be equal to the ellipsoid
7
(a) ImageNet, with ε = 4/255 for the baselines and εDGF = η4/255 for our attack, on pretrained (top) and
RobustBench (bottom) models. Left to right: proposed attack, AutoAttack, F-PGD.
(b) CIFAR100, with ε = 8/255 for the baselines and εDGF = η8/255 for our attack, on pretrained (top) and
RobustBench (bottom) models. Left to right: proposed attack, AutoAttack, F-PGD.
Fig. 3: ASR (in %) for both datasets, for all attacks, evaluated on different models. Color intensity indicates higher
transferability. Each row represents a different source model, based on which an attack is created. We observe that our
proposed attack enjoys a high transferability across a variety of models, and outperforms the baselines, thereby highlighting
the importance of deriving attacks from a principled methodology.
volume (controlled by an attack level we denote as εDGF) and solve for εDGF. Then, it can be proven
that εDGF = ηε, where η =
√
2n/(πe)(πndet(MD ))1/2n.
5.2 Results & discussion
The effect of CMD (and Gabor frames) on effectiveness and transferability. We evaluate the effec-
tiveness of the proposed attack on pretrained and RobustBench models of ImageNet and CIFAR100,
with fixed εDGF = η4/255 and εDGF = η8/255, respectively, and report the results in the diagonal
of the left heatmaps of Fig. 3a and Fig. 3b, respectively, with varying architectures, e.g., from CNN to
8
Transformers. As illustrated in the first column of Fig. 3, the proposed Gabor-based attack achieves
nearly ideal ASR on the pretrained models, and consistently high ASR on the RobustBench models.
This strong effectiveness can be owed to the structure of CMD (11), which departs fundamentally
from ℓp balls. By encoding the geometry of the underlying DGF, CMD enables the attack to distribute
energy across SF directions, being highly relevant to the models’ internal representations. Overall
results confirm that designing an optimization problem, endowed with a transform-aware perturba-
tion constraint set, is a key factor for a frequency-based attack to be highly effective on different
architectures, extending naturally from small- to large-scale datasets.
The transferability of our attack is also reflected in the off-diagonal entries of the left heatmaps
of Fig. 3a (ImageNet) and 3b (CIFAR100). For the sake of completeness, in Table 1, we also
summarize the average off-diagonal ASR of Fig. 3 – a common practice when examining cross-model
effectiveness [36, 38, 39]. An adversarial attack is transferable when generated on a source model, yet
successfully deceives unseen target models. We observe that our attack enjoys a high transferability
rate, across most of the source–target model combinations, with a mild reduction for the RobustBench
models. For both datasets, color intensity variations indicate that our attack generalizes beyond the
adversarial defense used for each source model, even under more advanced schemes than standard
adversarial training. We attribute this effect to the representation power of DGFs (cf. Section 3), to
handle SF patterns that naturally arise in images, so the attacks greatly exploit shared spectral biases
of different models; this enhances transferability. Therefore, with a DGF-based attack, we hit models
at their core: their sensitivity to SF-like features, being essential for effective feature extraction,
becomes their weakness. All in all, Table 1, and Fig. 3a and 3b, demonstrate strong cross-model
transferability, under both pretrained and robust regimes.
Baseline comparisons (and a note on visual fidelity). We compare the effectiveness and transfer-
ability of our attack against AutoAttack and F-PGD, on pretrained and RobustBench models, and
report the results in the heatmaps of Fig. 3a (ImageNet) and Fig. 3b (CIFAR100), with ε = 4/255 and
ε = 8/255, respectively, for the baselines, and εDGF = ηε for our attack. For clarity, we also present
the averaged off-diagonal ASR of each heatmap in Table 1. We observe that the proposed attack
achieves an almost identical self-model ASR to AutoAttack, which solves (1), thus confirming our mo-
tivation for designing the optimization problem (10) to derive SF attacks. In contrast, F-PGD follows
the formulation of (3) - (4), without resulting from an optimization problem. Our attack consistently
outperforms the baselines by means of source-target ASR, across pretrained and robust models alike,
implying higher transferability, even against strongly defended RobustBench models. Overall results
demonstrate that structured, overcomplete SF transforms, by aligning more naturally with data geome-
try, enable attacks to capture shared spectral sensitivities of architectures, more effectively than purely
spatial-/frequency-based attacks. These findings also pinpoint to a concrete path for creating more
robust models: incorporate transform-domain priors, enjoying additional structure, in adversarial
training. For instance, our attack is a solution to (10), so the latter can naturally replace the standard
ℓp-constrained inner maximization in adversarial training, to yield minθ maxδ∈CMD L(x + δ, y; θ), for parameters θ; we leave this strategy for future work (cf. Section 6).
We also examine visual quality, via SSIM, of adversarial samples of RobustBench models, illustrated
in Fig. 1a (ImageNet) and 2a (CIFAR100), with ε = 8/255 and ε = 16/255, respectively, for the
baselines, and εDGF = ηε for our attack; we visualize all three attacks in the spatial and frequency
domain, in Fig. 1b and 2b, respectively. While all methods retain a reasonable visual quality, our
attack outperforms the baselines, in terms of ASR and SSIM. We observe that AutoAttack leads to
pixel-aligned variations, reflecting the ℓ∞-norm geometry, while F-PGD produces smoother spatial
distortions, with energy concentrated in specific frequencies. On the contrary, our method distributes
energy along structured SF orientations, confirming our motivation for designing a perturbation set to
reflect the DGF geometry and overcompleteness. More broadly, Fig. 1 and 2 showcase that attacks
resulting from a maximization problem, with a constraint set relying on Gabor frames being closely
related to human perception (cf. Section 3), can be highly effective, while preserving visual fidelity.
```

## 原文图表

![fig3-heatmaps.png · PDF 第 8 页](assets/fig3-heatmaps.png)
![page-08-image-01.png · PDF 第 8 页](assets/page-08-image-01.png)
![page-08-image-02.png · PDF 第 8 页](assets/page-08-image-02.png)

<!-- pdf-extraction:end -->
