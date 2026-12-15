---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T07:04:08+00:00'
paper_title: Boosting Adversarial Transferability through Augmentation in Hypothesis Space
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Work
2.1. Transfer-based Attack in Image
The transferability of adversarial examples was first iden-
tified in the pioneering work on adversarial attacks,
FGSM [10]. Its iterative version, I-FGSM [17], achieves
better white-box attack performance but suffers from lower
transferability. MI [5] suggested that this issue arises
from the algorithm getting stuck in local maxima, intro-
ducing momentum techniques to solve it. This led to sev-
eral momentum-based attacks like NI [22], VMI [47], and
GRA [37]. Meanwhile, RAP [38] enhanced transferabil-
ity by searching adversarial examples with a flat loss land-
scape, but this requires more computational overhead. Later
methods like PGN [8] and NCS [39] have partially ad-
dressed this issue and achieved higher transferability.
On the other hand, enhancing input diversity through
transformations has become one of the most effective ap-
proaches to improve transferability. DIM [60] first pro-
posed and applied this idea by adjusting images to random
sizes and then padding them to a fixed size. Subsequent
research has largely focused on finding input transforma-
tions that can enhance transferability, such as SIM [23],
Admix [48], and DeCoWA [24]. More recently, SIA [50]
and BSR [46] decompose images into blocks and apply dif-
ferent transformations at the block level, further enhancing
diversity. Additionally, some works have attempted to pre-
dict the most suitable transformations for different samples.
For instance, AITL [62] uses a network to predict the most
effective transformation combinations, and L2T [69] learns
the optimal transformation trajectory for each sample.
Our method, OPS, utilizes input transformations but nei-
ther aims to enhance input diversity nor customizes trans-
formations for individual samples. Instead, it emphasizes
gradient diversity by randomly selecting transformations in
each iteration. This makes the optimization more computa-
tionally efficient (see the discussion in Appendix).
2.2. Adversarial Defense in Image
Researchers have been working to eliminate the threat
posed by adversarial attacks and have developed various de-
fense methods. Adversarial training [10, 31, 43, 53] incor-
porates adversarial examples into the training set to enhance
the robustness of models. For example, Tram`er et al. [43]
used adversarial examples generated on different models for
ensemble adversarial training, improving the model’s ro-
bustness against transfer-based attacks. Input purification
methods [20, 34, 35] aim to restore adversarial examples
19176
to natural samples. For instance, Liao et al. [20] trained
a High-level Representation Guided Denoiser (HGD) to re-
move adversarial noise from samples. Unlike the above em-
pirical defenses, certified defenses [4, 11, 63] provide prov-
able guarantees within a certain radius. For example, Cohen
et al. [4] trained an ImageNet classifier with a provable de-
fense radius based on randomized smoothing (RS).
2.3. Adversarial Attack Research in 3D Point Cloud
3D-Adv [59] is the first study on 3D point cloud adver-
sarial attacks, based on the C&W attack [2]. Many sub-
sequent studies have focused on generating adversarial ex-
amples with more natural shapes and making them harder
for humans to detect by adding regularization terms. For
example, KNN [44] incorporates knn distance into the loss
function, GeoA3 [52] proposes a geometry-aware loss term,
and HiT-ADV [30] introduces an imperceptibility score to
control perturbations in regions less sensitive to human vi-
sion. However, AdvPC [12] points out that these methods
produce adversarial examples that tend to overfit specific
models, leading to poor transferability. It then introduced
adversarial loss for reconstructing point clouds to alleviate
overfitting. Most of the following research has followed this
approach, with AOF [25] introducing adversarial loss for
low-frequency components and PF-Attack [13] introducing
adversarial loss for sub-perturbations.
Most 2D defense methods cannot be directly applied
to 3D tasks, but the defense strategies are universal. Liu
et al. [26] extended adversarial training [10] to the 3D do-
main. Zhou et al. [68] observed that adversarial point clouds
always contain outliers and proposed two simple input pu-
rification methods, SRS and SOR. Furthermore, they intro-
duced DUP-Net, which achieved better defense results by
adding an upsampling network after SOR. In contrast, IF-
Defense [58] focuses on the implicit function representation
of 3D objects, using an occupancy network [32] to recover
clean point clouds from the attacked point clouds. Certified
defenses have also been explored in point cloud research.
Liu et al. [27] introduced the first certified defense for point
clouds based on random sampling.
```

<!-- pdf-extraction:end -->
