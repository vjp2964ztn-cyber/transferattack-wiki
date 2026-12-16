---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2308.10601
  title: Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2 RELATED WORK
This section provides a brief overview of the adversarial attacks and
the improved domain generalization with style transfer networks.
2.1 Adversarial Attacks
After Szegedy et al. [39] identified adversarial examples, many at-
tacks have been developed to generate adversarial examples. Good-
fellow et al. [12] proposed the Fast Gradient Sign Method (FGSM)
to generate adversarial examples with one step of gradient update.
Kurakin et al. [20] further extend FGSM to an iterative version
with a smaller step size 𝛼, denoted as I-FGSM, which exhibits su-
perior attack success rates in the white-box setting. On the other
hand, black-box attacks are more practical since they only access
limited or no information about the target model. Query-based
attacks [1, 5, 47] often take hundreds or even thousands of queries
to generate adversarial examples, making it inefficient. By contrast,
transfer-based attacks [8, 25, 46] generate the adversarial on the
surrogate model without accessing the target model, leading to
great practical applicability and attracting increasing attention.
Unfortunately, although I-FGSM has exhibited great effectiveness
in the white-box setting, it has low transferability when attacking
black-box models. To boost the adversarial transferability, Liu et
al. [25] proposed an ensemble-model attack that attacks multiple
models simultaneously. Dong et al. [8] integrated momentum into
I-FGSM (called MI-FGSM) to stabilize the update direction. Lin et al.
[23] adopted Nesterov’s accelerated gradient to further enhance the
transferability. Wang et al. [42] considered the gradient variance
of the previous iteration to tune the current gradient. Wang et al.
[45] proposed enhanced momentum by accumulating the gradient
of several data points in the direction of the previous gradient for
better transferability.
Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer MM ’23, October 29–November 3, 2023, Ottawa, ON, Canada.
Inspired by the data augmentation strategies [6, 30], various
input transformation methods have been proposed to effectively
boost adversarial transferability. Xie et al. [52] proposed to adopt
diverse input patterns by randomly resizing and padding to gen-
erate transferable adversarial examples. Dong et al. [9] used a set
of translated images to optimize the adversarial perturbations, and
approximated such process by convolving the gradient at untrans-
lated images with a kernel matrix for high efficiency. Lin et al. [23]
leveraged the scale-invariant property of DNNs and thus averaged
the gradients w.r.t. different scaled images to update adversarial
examples. Wang et al. [44] mixed up a set of images randomly sam-
pled from other categories while maintaining the original label of
the input to craft more transferable adversaries. Long et al. [26]
proposed a novel spectrum simulation attack to craft more trans-
ferable adversarial examples by transforming the input image in
the frequency domain.
2.2 Domain Generalization with Style Transfer
The success of DNNs heavily relies on the i.i.d. assumption, i.e.,
training and testing datasets are drawn from the same distribu-
tion. When such an assumption is violated, DNNs usually suffer
from severe performance degradation [32]. A typical solution to
domain bias is transfer learning, in which a network is pre-trained
on a related task with a large dataset and then fine-tuned on a
new dataset [33, 54]. However, transfer learning needs to reuse
the same architecture as that of the pre-trained network and care-
ful application of layer freezing to prevent the prior knowledge
from being forgotten during fine-tuning. Domain adaptation is an-
other way to address domain bias, which encompasses a variety
of techniques for adapting a model post-training to improve its
accuracy on a specific target domain. It is often implemented by
minimizing the distance between the source and the target feature
domains in some manner [15, 21]. Though domain adaptation is
usually effective, its functionality is limited since it can only help a
model generalize to a specific target domain. Domain generaliza-
tion [4, 58] aims to address the issue by learning data from diverse
domains to boost the model generalization on other unseen do-
mains. Recently, various style augmentation methods have been
proposed to explore domain generalization. Wang et al. [49] pro-
posed a style-complement module that generates stylized images
to enhance the generalization on unseen target domains. Jackson
et al. [17] proposed data augmentation-based random style transfer
to improve the robustness of the convolutional neural networks,
which can also enhance the robustness to domain shift. Inspired by
the above works, we postulate that introducing data from different
domains to craft adversarial examples can also improve adversarial
transferability.
```

<!-- pdf-extraction:end -->
