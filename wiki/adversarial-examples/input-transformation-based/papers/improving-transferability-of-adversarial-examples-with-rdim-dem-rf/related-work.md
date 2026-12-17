---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble
  and Region Fitting
section: related-work
resource: paper.pdf#page=4
sources:
- id: pdf
  resource: paper.pdf#page=4
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2112.06011v1
  title: Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble
    and Region Fitting
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=4)

<!-- pdf-extraction:start -->

## 原文

```text
2 Related Work
Recent work has demonstrated that DNNs are challenged by their vulnerabil-
ity to adversarial examples [3,28]. The primary purposes of adversarial example
generating methods are high attack success rates with minimal size of pertur-
bations [6]. Attack methods in the classiﬁcation task can be categorized into
three types—the gradient-based attacks [8,11,15], the score-based attacks [21]
and the decision-based attacks [5,7]. In addition, adversarial examples exist in
face recognition [4], object detection [10], semantic segmentation [1], etc.. In this
paper, we focus on gradient-based attacks of the classiﬁcation task.
Gradient-based attacks can be categorized into three parts—the gradient pro-
cessing part, the ensemble part and the input preprocessing part. In the gradient
processing part, Goodfellow et al. [11] proposed the fast gradient sign method
(FGSM) to craft adversarial examples by performing one-step update eﬃciently.
Kurakin et al. [14] extended FGSM to the basic iterative method (BIM) and
showed the powerful ability of BIM in white-box attacks but lousy performance
in black-box attacks. Dong et al. [8] proposed the momentum iterative fast gra-
dient sign method (MI-FGSM) to boost success rates in black-box attacks by
integrating a momentum term into BIM. Lin et al. [17] proposed the Nesterov
iterative fast gradient sign method (NI-FGSM) to further improve the transfer-
ability of adversarial examples by adapting Nesterov accelerated gradient into
Improving the Transferability with RDIM, DEM and RF 5
MI-FGSM. In the ensemble part, Dong et al. [8] proposed a model ensemble
method to fool robust black-box models obtained by ensemble adversarial train-
ing. Lin et al. [17] used a set of scaled images to achieve model augmentation
and named it scale-invariant attack method (SIM). In the input preprocessing
part, Dong et al. [9] proposed the translation-invariant attack method (TIM)
to generate adversarial examples that are less sensitive to the discriminative re-
gions. Xie et al. [32] proposed the input diversity (DIM) to generate adversarial
examples by iteratively applying the random transformation to input examples.
Most of defenses can be categorized into two types—adversarial training
and input modiﬁcation. Adversarial training [11] mainly augmented the training
dataset by its adversarial examples during the training process to broaden the
discriminative regions [15]. Additionally, Tram`er et al. [29] further improved the
robustness of defense models and proposed the ensemble adversarial training by
augmenting clean examples with adversarial examples crafted for various mod-
els. Input modiﬁcation aimed to reduce the inﬂuence of adversarial examples
on models by mitigating adversarial perturbations through diﬀerent modiﬁca-
tion methods. Xie et al. [31] employed random resizing and padding to defense
against the adversarial attacks. Liao et al. [16] reduced the eﬀects of adversarial
perturbations using high-level representation guided denoiser.
```

<!-- pdf-extraction:end -->
