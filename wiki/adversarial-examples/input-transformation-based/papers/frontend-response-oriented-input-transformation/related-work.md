---
type: Input transformation-based
title: Related Work
description: 相关工作分三块：迁移攻击的四类既有路线（梯度、输入变换、高级目标、生成与模型相关）、对抗防御（AT、特征压缩、HGD、NRP、DiffPure 等），以及模型集成与「隐式集成」的关系，用来说明本文视角的位置。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T06:08:12+00:00'
paper_title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
section: related-work
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2511.17688v2
  title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
2 Related Work
2.1 Adversarial Attacks
2.1.1 Gradient-based Attacks
Adversarial attacks generate adversarial examples by
applying imperceptible perturbations to input data,
causing deep neural networks to make incorrect pre-
dictions. Szegedy et al. [42] first revealed the vul-
nerability of DNNs to adversarial examples. Good-
fellow et al. [11] proposed the Fast Gradient Sign
Method (FGSM), which generates perturbations us-
ing a single-step gradient update. Kurakin et al. [19]
extended FGSM to the iterative I-FGSM, improving
white-box attack effectiveness. However, adversar-
ial examples generated in white-box settings often
show limited transferability to black-box models [27].
Momentum-based attacks, such as MI-FGSM and NI-
FGSM, improve transferability by stabilizing the op-
timization direction [7, 22].
Beyond input-space loss optimization, another line
of work improves transferability from the feature per-
spective. ILA [17] enhances transferability by ampli-
fying adversarial perturbations along intermediate-
layer feature directions. FIA [54] exploits object-
aware feature importance to reduce model-specific
overfitting and improve black-box transferability.
These studies suggest that transferable perturbations
are related not only to final prediction loss, but also
to attack-relevant feature information shared across
models.
2.1.2 Input Transformation-based Attacks
Input transformation-based attacks have been widely
studied to improve adversarial transferability. These
methods apply transformations to the current adver-
sarial input and aggregate gradients over transformed
views, making the generated perturbation less depen-
dent on a single input pattern or surrogate model.
Existing methods design transformations from differ-
ent perspectives. DIM [56] randomly resizes and pads
input images to introduce scale variations, TIM [8]
exploits translation-invariant gradients, and SIM [22]
optimizes perturbations over scaled copies of the in-
put. Admix [50] mixes the input with images from
other categories, while CWT [24] and DeCoWA [23]
introduce constrained variations to preserve seman-
tic or structural consistency. BSR [48] shuffles and
rotates image blocks to diversify model attention.
Beyond individual operators, AITL [59], SIA [52],
L2T [62], and OPS [12] explore how to combine or
select transformation operators during attack opti-
mization. SID [61] exploits spatial invariance by con-
structing multi-scale and multi-position transformed
inputs. These studies show that diverse transformed
views can improve transferability. However, most ex-
isting methods mainly explain transformations from
image-level diversity, semantic preservation, atten-
tion responses, or operator-combination strategies,
while paying less attention to how transformed views
are represented by the surrogate-model frontend and
how these induced frontend responses participate in
gradient aggregation. This motivates us to revisit
input transformation-based attacks from an implicit
ensemble and frontend-response perspective.
2.1.3 Interpretations of Input
Transformation-based Attacks
Recent studies have also attempted to explain why
input transformation-based attacks improve adver-
sarial transferability. One common explanation is
transformed-image diversity, where diverse views re-
duce dependence on a single input pattern. SIA ap-
plies different transformations to segmented image
regions, while L2T learns transformation strategies
to generate effective transformed views during at-
3
tack optimization [52, 62]. Another explanation em-
phasizes semantic or structural preservation, arguing
that useful transformations should not destroy ob-
ject semantics or global image structure, as reflected
in CWT and DeCoWA [24, 23].
Another line of interpretation focuses on model-
side responses induced by transformed inputs. BSR
explains transferability through attention-response
diversity, where block shuffling and rotation diver-
sify model attention patterns [48]. OPS treats input
transformations as pre-processing operators inserted
before the surrogate model, forming diverse compos-
ite mappings and augmenting the implicit hypothesis
space [12]. These studies suggest that input transfor-
mations are not only image-level operations, but also
affect how the surrogate model responds to trans-
formed views.
Recent analyses further show that input transfor-
mations can influence internal feature responses. In-
put Transpose observes that simple input-level trans-
formations can induce low-level feature-map fluc-
tuations [46]. FAUG studies transferability from
the feature-augmentation perspective by perturbing
intermediate representations [47]. Frequency- and
multi-scale-based methods, such as FSA and DEM,
further suggest that transformed inputs or trans-
formed gradients may affect model responses across
different frequency bands or spatial scales [60, 63].
Overall, existing interpretations cover image diver-
sity, semantic or structural preservation, attention-
response diversity, hypothesis-space augmentation,
internal feature variations, and frequency/multi-scale
responses.
2.2 Adversarial Defense
To mitigate adversarial attacks, researchers have de-
veloped various defense strategies. Madry et al., pro-
posed PGD-based Adversarial Training (AT), which
improves robustness but incurs high computational
costs [31]. Tram´er et al., introduced Ensemble Ad-
versarial Training [45], resulting in robust models
such as ens3 adv Inception-V3, ens4 adv Inception-
V3, and ens2 adv Inception-ResNet. Xu et al., pro-
posed feature squeezing, including bit-depth reduc-
tion (Bit-RD), to compress input features and de-
tect adversarial examples [57]. Liao et al., introduced
high-level representation-guided denoisers (HGD) to
purify adversarial perturbations [21]. Cohen et al.,
employed randomized smoothing (RS) to train cer-
tifiably robust classifiers [5]. Wong et al., devel-
oped a single-step adversarial training method to re-
duce computational cost while maintaining robust-
ness [55]. Naseer et al., proposed Neural Representa-
tion Purifiers (NRP) against transferable adversarial
attacks [32]. Nie et al., proposed DiffPure, which uses
diffusion models to remove adversarial perturbations
through forward diffusion and reverse denoising [33].
```

<!-- pdf-extraction:end -->
