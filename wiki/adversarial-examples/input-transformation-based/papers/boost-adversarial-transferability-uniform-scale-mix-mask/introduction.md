---
type: Input transformation-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Boost Adversarial Transferability by Uniform Scale and Mix Mask Method
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2311.12051v1
  title: Boost Adversarial Transferability by Uniform Scale and Mix Mask Method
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
Deep neural networks (DNNs) have demonstrated re-
markable success in computer vision tasks. However, recent
research has revealed that adding imperceptible perturba-
tions to images can deceive these models[7], posing serious
security concerns. For example, such attacks can compro-
mise personal safety in autonomous driving[21] or cause
issues with facial recognition systems[24]. One concerning
phenomenon is that adversarial examples crafted to deceive
one model can also fool other models, even if they have
Clean
 TIM
 DIM
SIM
 SIT
 Admix
 US-MM
(ours
Source Image
Figure 1. A collection of heatmaps about the source image
and adversarial examples crated by DIM [35], TIM[4], SIM[16],
SIT[33], Admix[31] and our proposed US-MM. The red regions
are of significance in model prediction.
different architectures and parameters. This transferability
of adversarial examples has garnered widespread attention.
Attackers can exploit this property without having detailed
knowledge of the target model, making it a black-box at-
tack. While these adversarial example generation methods
were initially proposed for white-box attacks where the at-
tacker has complete knowledge of the target model, they can
still suffer from overfitting issues with the source model.
This can result in weak transferability when these adversar-
ial examples are used to attack other black-box models.
For boosting the transferability of adversarial examples
in black-box setting, various approaches have been pro-
posed. The optimizer-based methods[3, 6, 14, 16, 22, 30]
improve adversarial transferability by optimizing the re-
search routine and the target points. The mid-layer-based
methods[5, 11, 34, 37, 39] try to decrease the influence from
the specific model. These methods design the loss function
elaborately to enlarge the distance of features in intermedi-
ate layers between adversarial example to improve the gen-
eralization. The ensemble-model methods[3, 15, 17, 36]
utilize the generalization from multiple networks. These
models attack multiple networks at the same time and max-
imize the sum of model losses. The methods based on
1
arXiv:2311.12051v1  [cs.CV]  18 Nov 2023
input transformation try to introduce transformed images,
e.g. scale transformation, to craft adversarial examples.
Current works indicate that adding additional information
from those transformed images can enhance the adversarial
transferability[18, 38]. These methods achieved leadership
in computational performance and attack effectiveness.
However, in the current state-of-the-art transformation-
based attacks, there is a lack of focus on the importance
of transformation factors. These factors play a crucial role
in the generation of adversarial examples and greatly im-
pact the effectiveness of the corresponding methods. For
instance, the Scale-Invariant Method (SIM)[16], one of the
top-performing methods, uses an exponential scale to in-
corporate features from different scale-levels into the tar-
get image. While this strategy has been shown to enhance
the transferability of adversarial examples, the use of mul-
tiple scales can limit their effectiveness when the number
of scales increases. As a result, SIM requires careful se-
lection of scale-invariant factors to achieve optimal perfor-
mance. The most recent model, Admix[31], takes advan-
tage of the mixup strategy, where information from images
of other classes is introduced to further improve transfer-
ability. However, this mixup strategy is limited by its linear
approach, which weakly adds information without adapta-
tion. Additionally, this linear mix can also damage some
pixel regions in the source image, leading to limited trans-
ferability of the adversarial examples.
To address these issues, we propose a novel and flexi-
ble attack method called the Uniform Scale and Mix Mask
Method (US-MM). The US component overcomes the lim-
itations of SIM by uniformly sampling scale values within
an interval. The MM component improves upon the mixup
strategy by using mix masks for multiplication instead of
addition. Each component can directly improve the trans-
ferability of adversarial examples, and the combination of
the two can further enhance performance. Additionally, the
two parts of US-MM can be integrated into other attack
methods separately to achieve even stronger results.
Our contributions are summarized as follows:
• We propose a novel method called Uniform Scale Method
(US) which uniformly samples scale values within an in-
terval while considering the upper and lower bounds for
the perturbations. This approach can effectively address
the issue from large number of scale copies.
• We propose a novel non-linear mixup strategy, namely
Mix Mask Method(MM), that incorporates the mix im-
age into the mask. This approach can effectively enhance
information addition and overcome the issue of damaged
regions in the source image.
• We conduct ablation experiments to validate the effec-
tiveness of both the US and MM methods. The results
showed that both methods can significantly improve the
transferability of adversarial examples individually. Ad-
ditionally, we explored the effect of hyper-parameters on
the performance of these methods.
• We conduct a comparison experiment on the bench-
mark dataset ImageNet, using 5 state-of-the-art baselines.
Experimental results show that the proposed US-MM
method achieves significantly higher transfer attack suc-
cess rates compared to the baselines. Under optimal set-
tings, US-MM achieves an average improvement of 7.3%
over the best-performing baseline method.
```

<!-- pdf-extraction:end -->
