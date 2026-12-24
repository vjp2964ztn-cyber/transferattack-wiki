---
type: Model-related
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-24T11:20:56+00:00'
paper_title: Generating Adversarial Examples with Better Transferability via Masking Unimportant Parameters
  of Surrogate Model
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2304.06908v1
  title: Generating Adversarial Examples with Better Transferability via Masking Unimportant Parameters
    of Surrogate Model
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
III. METHOD
In this section, we ﬁrst present a Taylor expansion-based
metric for calculating the parameter importance score. Based
on this metric, we present a technique for boosting transfer-
based attacks that masks the unimportant parameters at each
iteration.
A. Parameter Importance Score
Existing transfer-based attack methods generate adversarial
examples by maximizing the loss function (1) and improving
the transferability of the adversarial examples by using ad-
vanced optimizers that help to escape the local maxima. The
parameter θ in (1) is considered as a constant in these works.
Inspired by the analogy of surrogate models to training data
in [2], we propose that the quality of θ is also a key factor
for the transferability, just as noisy data can be detrimental to
generalizability.
However, work on network pruning suggests that DNNs are
often over-parameterized. For example, Li et al. [16] showed
that even after removing 50% of the convolutional kernels
from the ﬁrst convolutional layer of a VGG16 model [17]
based on the L1-norm, the accuracy degradation of the VGG16
model on CIFAR-10 dataset [18] was still negligible. Since
there are redundant parameters for prediction, it is natural to be
concerned about the impact of these redundant parameters on
the generation of adversarial examples. While previous work
on preventing overﬁtting can alleviate this effect, explicitly
removing these parameters is also a worthwhile consideration,
and the two types of approaches can be naturally combined to
achieve better performance. To this end, we ﬁrst introduce a
method to calculate the importance scores of model parameters
in this subsection. Based on the calculated scores, we can
explicitly identify and mask unimportant parameters during the
generation of adversarial examples, which will be presented in
the next subsection.
Given an image x and its true label y, assume that Vi
represents the importance score of the i-th parameter θi for
predicting the category of image x as label y. It can be deﬁned
intuitively as Vi = |L(x,y,θ) −L(x,y,θ−θiei)|, where ei
denotes a one-hot vector consisting of zeros in all elements
except for a single one in i-th element. It means how much
the loss function change after setting θi to zero. However,
calculating the importance scores for all parameters in this way
requires a number of forward propagations proportional to the
model size, which is intractable for large DNNs. To reduce
the computational overhead, It was approximated in [8] by
using the ﬁrst-order gradient information based on the Taylor
expansion as follows:
Vi = |L(x,y,θ) −L(x,y,θ−θiei)|≈|∂L(x,y,θ) ∂θi θi|. (5)
According to (5), the importance scores of all parameters
can be calculated simultaneously in just one step of backprop-
agation.
B. The MUP-Based Attack Algorithm
In this subsection, we propose a technique for boosting ex-
isting optimizers by masking unimportant parameters (MUP).
We take assisting MIM as an example, call it MUP-MIM, and
𝑥𝑡
Pretrained surrogate  model
Calculate importance score
(Section III.A)
Inject dropout layer(s)
3.8 5.1 4.2 0.3 3.7
Sample
Masking unimportant parameters
(Section III.B)
𝑥𝑡+1
MIM
𝑥𝑡+1
GN-MIM
𝑥𝑡+1
MUP-MIM
Optimize
(Section II.A)
New surrogate model
1.7
Dropout Layer
New surrogate model
Optimize
(Section II.A)
Optimize
(Section II.A)
Fig. 2. An illustration of the MUP technique and the approach of ghost network (GN) during a round of iteration for generating adversarial examples (taking
the optimizer MIM as an example).
illustrate it in Fig. 2. Only two layers of the surrogate models
are drawn in Fig. 2 for simplicity. The standard MIM and the
MIM assisted by the comparative work ghost network (GN) [9]
are also illustrated in Fig. 2, and the latter is called GN-MIM.
As can be seen in Fig. 2, the pretrained surrogate model is
ﬁxed in MIM, while it is changing dynamically when using
GN and MUP.
Given a hyperparameter masking ratio r, MUP will mask
unimportant parameters at each iteration. To do this, the
important scores V are calculated as described in Section
III.A. Then, the r ×|V| elements in V with the smallest
score are considered as unimportant parameters. This process
is simple and can be naturally integrated into any gradient-
based optimizer. We take the basic MIM as an example and
summarize the algorithm MUP-MIM for assisting MIM with
MUP in Algorithm 1. At each iteration, the importance scores
are ﬁrst calculated (Step 3). Then, a binary mask of the same
shape as θ is obtained based on the given masking ratio r
(Step 4-5). The modiﬁcation to the standard MIM is that the
gradient vector δt+1 is computed with the model θ ⊙ M,
whose unimportant parameters are masked (Step 6). Here the
⊙ denotes an element-wise product. The subsequent steps are
the same as for MIM (Step 7-8). Finally, the produced xN is
the generated adversarial example. Since the unimportant pa-
rameters are masked at each iteration, the generated adversarial
example avoids overﬁtting them and has higher transferability,
as will be demonstrated in Section IV.B.
It is straightforward to integrate MUP into other optimizers.
Two improved versions of MIM are considered in this paper,
namely SIM [6] and TAIG-R [7], which are introduced in
Section II.A. Assisting SIM with MUP (called MUP-SIM),
only the gradient δt+1 in Step 6 needs to be computed as
Algorithm 1 MUP-MIM:Masking unimportant parameters for
assisting MIM.
Input: Input image x and its ground-truth label y, pretrained
surrogate model θ, number of iteration N, momentum factor
µ, step size β, the maximum allowed magnitude of
perturbation ϵ, masking ratio r.
Output: The generated adversarial example xN with
‖xN −x‖∞≤ϵ
1: x0 ←x,g0 ← 0.
2: for t← 0 to N − 1 do
3: V ←|∂L(xt ,y,θ) ∂θ ⊙θ|. ⊿ (5)
4: Let τ be the r×|V|-th smallest element in V .
5: M ←V >τ. ⊿ A binary mask.
6: δt+1 ←∇xL(xt,y,θ⊙M ). ⊿ (2)
7: gt+1 = µ·gt + δt+1/‖δt+1‖1. ⊿ (3)
8: xt+1 = Clipϵ x{xt + β· sign(gt+1)}. ⊿ (4)
9: end for
follows:
δt+1 = ∇x
m−1∑
i=0
L(xt/2i,y,θ⊙M ). (6)
Similarly, using MUP to assist TAIG-R (called MUP-TAIG-R)
only requires to compute δt+1 in Step 6 as follows:
δt+1 = ∇x
S∑
i=1
L( i Sxt + U (−ϵ,ϵ),y,θ⊙M ). (7)
The comparative work ghost network (GN) [9] is also shown
in Fig. 2, which manually injects some dropout layers into
the pretrained surrogate model to assist MIM. The authors
of GN claim to do this in order to sample a sub-network at
each iteration. And in our opinion, this is equivalent to ran-
domly masking some neurons. In contrast, MUP is selectively
masking some parameters, which are called synapses in com-
putational neuroscience. Therefore, MUP has two advantages
over GN in terms of the way to identify the parameters to
be masked. Firstly, the proposed MUP is input-dependent and
is able to model the effect of input data on the importance
scores, and is therefore more theoretical. Secondly, MUP has a
ﬁner granularity in identifying unimportant parameters, since
masking a neuron in GN is equivalent to masking a group
of synapses. Besides the difference in the way to identify the
parameters to be masked, GN needs to manually specify some
locations to inject dropout layers, while not needed in MUP, so
MUP is more convenient to be applied on a new architecture
without any customization.
```

## 原文图表

![fig2-mup-procedure.png · PDF 第 4 页](assets/fig2-mup-procedure.png)
![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)

<!-- pdf-extraction:end -->
