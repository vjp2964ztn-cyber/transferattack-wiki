---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Frame the adversary: a structure-aware attack methodology'
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2609.31128
  title: 'Frame the adversary: a structure-aware attack methodology'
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
Frequency-based attacks [36, 40, 43, 44] have recently emerged as a powerful paradigm in adversarial
learning. By leveraging the sensitivity of models to frequency components of the data, these attacks
reveal vulnerabilities that often remain hidden in the spatial domain. This helps prevent catastrophic
failures in safety-critical vision systems or privacy protection, since frequency-based attacks are
highly effective, even across unseen target models, thus implying high transferability [32, 36, 44].
The latter is often attributed to the ability of frequency-based attacks to exploit shared spectral biases
inherent to neural architectures [17, 33], rather than overfitting to model-specific spatial features,
thereby targeting common vulnerabilities that persist across diverse model designs.
40th Conference on Neural Information Processing Systems (NeurIPS 2026).
arXiv:2609.31128v1  [cs.LG]  25 Sep 2026
Most existing approaches rely on projected gradient descent (PGD) [29], by directly “plugging in” to
the attack pipeline a frequency transform, e.g., Fourier [43], discrete cosine [19], or wavelet [28, 42],
along with a selection mechanism on the transformed data. The motivation behind this mechanism
hinges upon selectively amplifying or suppressing low-/high-frequency components, that carry the
most structural information, thus exposing vulnerabilities that remain hidden in the pixel space. In this
way, manipulating spectral information offers a more efficient attack regime, enabling perturbations
that achieve higher attack success rates, with comparable computational effort.
Despite their success, state-of-the-art (SotA) frequency-based attacks are not accompanied by a
theoretical justification of their design, thereby carrying a strong frequency bias. What is more,
such attacks do not generally emerge as solutions to an open optimization problem, which, in
turn, would reflect the true nature of adversarial learning in the presence of transforms, and help
explaining the effectiveness and transferability of the attacks. Still, a few recent works have pro-
posed optimization problems for creating frequency-based adversarial attacks [19, 45], but these are
application-dependent, thus rendering the generalization to other settings unclear. The interaction
between the attack constraint, the transform-domain representation, and the resulting perturbation
structure is thus not fully understood yet. Without a principled methodology explaining the effective-
ness and transferability of frequency-based attacks, it remains elusive whether attacks should rely on
certain frequency components and in what way [18, 35, 43, 46].
(a) Example ImageNet adversarial images, with
SSIM quality and ASR attack efficiency values.
Bold letters indicate the method with the best per-
formance in terms of both evaluation metrics.
(b) Spatial (top) and frequency (bottom) representation of the pro-
posed attack and the two baselines, corresponding to the adversarial
examples of Fig. 1a. In contrast to the baselines, our attack enjoys
strategically-placed energy localization, combining the “best of both
worlds”. This allows it to align with the model’s spectral sensitivities,
exploiting critical feature extraction pathways to achieve the best
attack success rate.
Fig. 1: Evaluation of the baselines (ε = 8/255) and our attack (εDGF = η8/255), on an exemplary RobustBench model [1].
Motivated by recent advances in frequency-based adversarial attacks, and by the lack of a principled
method and solid understanding of their underpinnings, in this paper, we aim to address the following
core question:
What are the underlying mechanisms of success of frequency-based adversarial attacks? (†)
To that end, our main contributions are as follows:
• We propose a new attack methodology, based on overcomplete (non-orthogonal) spatial-
frequency (SF) transforms, which are popular tools for image-processing tasks [25, 31]. The
overcompleteness enables flexible and structured representations that orthogonal transforms
like Fourier or the discrete cosine cannot capture in baseline frequency-based attacks.
• Our framework consists of designing an optimization problem, with a cornerstone being the
introduction of a new perturbation set for constraining the attacks, which satisfy a weighted
SF norm constraint. The latter spreads attack energy across structured SF directions, aligned
with models’ spectral sensitivities, making the attack more effective and transferable. We
employ PGD w.r.t. the proposed set and prove that its projection yields a closed-form
2
attack, as the solution to our optimization problem. To the best of our knowledge, this is
the first principled methodology giving a convincing partial answer to (†), by exploiting the
geometry of the set constraining the attacks, through the structure of the SF transform.
• We evaluate the success of our proposed framework through a series of experiments. Our
findings are three-fold: a) our attack is highly effective on a range of different source-target
models, exposing vulnerabilities even of defended models, thereby indicating high trans-
ferability; b) comparisons with SotA representative spatial- and frequency-based attacks
demonstrate that our method outperforms the baselines in terms of effectiveness and trans-
ferability, while preserving the underlying image structure. This behavior showcases that
attacks resulting from a well-defined optimization problem, while respecting the structure of
the transforms involved, can enjoy improved performance, without sacrificing visual quality;
c) the observed transferability sheds light on the underpinnings of frequency-based attacks:
structuring the perturbation set via geometry-aligned transforms, is key to capturing spectral
sensitivities shared across architectures, bolstering our theoretical framework.
Overall, our principled methodology illuminates – beyond common high/low frequency assumptions
– the effectiveness and transferability of frequency-based adversarial attacks, offering a flexible alter-
native to manually designed frequency selection strategies in the attacks. This enables a systematic
study of how properties of involved transforms influence adversarial vulnerability. Our framework
could be deployed as a testbed for developing more robust evaluation protocols and defenses that
explicitly account for transform-domain structure, e.g., benchmarking robustness for structured,
transformed-based perturbation sets. Finally, it could contribute to the development of a more holistic
understanding of models’ vulnerabilities to data perturbations, towards building safer AI systems.
```

## 原文图表

![fig1-evaluation.png · PDF 第 2 页](assets/fig1-evaluation.png)
![page-02-image-01.png · PDF 第 2 页](assets/page-02-image-01.png)
![page-02-image-02.png · PDF 第 2 页](assets/page-02-image-02.png)

<!-- pdf-extraction:end -->
