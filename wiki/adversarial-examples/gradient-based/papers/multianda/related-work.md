---
type: Gradient-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution
  Learning
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/CVPR2024/html/Fang_Strong_Transferable_Adversarial_Attacks_via_Ensembled_Asymptotically_Normal_Distribution_Learning_CVPR_2024_paper.html
  title: Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution Learning
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Work and Preliminaries
Our study mainly focuses on the black-box and transfer-
based threat model, as they may bring more security and
safety risks due to their practical applicability [8, 34].
2.1. Black-Box Adversarial Attacks
Essentially, the adversarial attack algorithms intend to max-
imize the loss function L(·), e.g., the cross entropy loss
for classification tasks, to search for the adversaries xadv
[14, 39], with the constraints of l∞ norm bound ε, as shown
in (1):
max
xadv
L(xadv , y) s.t. ||xadv − x||∞ ≤ ε, (1)
where x, xadv , y are the legitimate input, the adversarial
example and the true label, respectively.
Among prior work, the fast gradient sign method
(FGSM) [14] and its iterative version, the basic iterative
method (BIM) [20] resort to linearizing the non-concave
loss function and realize the attack with one-step update or
iterative updates, as shown in (2):
x(t+1) adv = Φ(x(t) adv + α · sign(∇xL(x(t) adv , y)| {z }
δ(t)
)), (2)
where x(t+1) adv , δ(t) are the adversarial example and pertur-
bation at the t-th step, x(0) adv is the legitimate input, and Φ(·)
is the projection function on the ε-ball.
These attacks are more effective under white-box scenar-
ios, whereas they tend to overfit the model parameters and
hardly transfer to unknown architectures [21]. Thus, many
works have been proposed to improve the transferability of
adversarial examples, which can be divided into three cat-
egories. The first group focuses on the iterative optimizing
process by considering momentum [8], Nesterov acceler-
ated gradient [25], and variance reducing [45] to search for
the optimal solutions. The second group attempts to attack
24842
the mid-layers by disrupting the critical object-aware fea-
tures [12, 16, 31, 46, 52]
Moreover, the third stream of methods adopt the com-
monly used generalization techniques by introducing diver-
sity. These techniques encompass data augmentation [15,
19], such as resize and padding [49], translation [9]; and
other integrated augmentation strategies, including combin-
ing multiple linear transformations [4], modifying the pixel
values with multiple scales [25], integrating more informa-
tion from other images [7], and using the sum of the gradi-
ents from intensity augmented images [17].
Similar to our study, existing attack approaches also try
to determine the explicit adversarial distributions. PGD
[29] resolves the inner maximization problem by the ran-
dom restart strategy. However, the uniformly drawn sam-
ples tend to lie densely around the natural image [10]. Li
et al. [23] propose N attack to define and learn an adversar-
ial distribution. However, their work is under a query-based
threat model, i.e., it has to access the output scores for each
input from the black-box defense model, which weakens its
scalability in real-world applications. Additionally, Dong et
al. [10] propose to formulate the adversarial perturbations
via a learned distribution for adversarial distributional train-
ing (ADT). Similar to N attack, ADT crafts the adversarial
examples centered with the natural input x, which may fail
in generating adversarial examples once the input is a little
bit far away from the boundary. Conversely, ANDA gener-
ates adversaries around the optimal x∗ adv . In this case, the
adversaries are more prone to successful attacks. From the
facets of implementation, ADT focuses on learning a distri-
bution from a large amount of training data for adversarial
training. Our proposed method tries to collect the trajec-
tory information during the optimization process for each
natural input. Thus, these crucial differences make two
approaches suitable for distinct tasks: inner maximization
problem for adversarial training (ADT) and transfer-based
black-box attack (ANDA and MultiANDA).
2.2. Asymptotic Normality of SGD
Maddox et al. [28] point out that the trajectory of stochas-
tic gradient descent (SGD) can be regarded as the Bayesian
posterior distribution over the random variables to be opti-
mized, e.g., the model parameters in the case of the DNN
training. Following this theory, they propose a Gaussian
posterior approximation method (SWAG) based on the first
two moments of SGD iterations for model calibration or un-
certainty quantification. In the prior work, Mandt et al. [30]
provide a more detailed analysis of the stationary distribu-
tion of SGD iterations with a constant learning rate, also
termed the asymptotic normality of SGD [44]. Such analy-
sis can be traced back to the work by Ruppert [36], Polyak
and Juditsky [35] known as Polyak-Ruppert averaging, and
still an active research subject for SGD [5]. Furthermore,
inspired by deep ensembles [22], Wilson and Izmailov [47]
carried out an extensive empirical study, demonstrating that
applying SWAG only with multiple randomly initialized
models can significantly improve the model performance.
They emphasize that this benefits from the multimodal ef-
fects of the mixture Gaussian distributions and, in turn,
boosts the contribution of each additional sample in the op-
timization procedure. In this paper, we adopt these theories
to innovatively model the posterior distribution of perturba-
tions to search for potent adversarial examples.
```

<!-- pdf-extraction:end -->
