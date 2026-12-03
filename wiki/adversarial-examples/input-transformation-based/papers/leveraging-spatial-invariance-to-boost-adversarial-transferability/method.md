---
type: Input transformation-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-03T11:56:33+00:00'
paper_title: Leveraging Spatial Invariance to Boost Adversarial Transferability
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/ICCV2025/papers/Zhou_Leveraging_Spatial_Invariance_to_Boost_Adversarial_Transferability_ICCV_2025_paper.pdf
  title: Leveraging Spatial Invariance to Boost Adversarial Transferability
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
3. Methodology
3.1. Preliminaries
For a classification model f with parameters θ serving as the
victim model, and a clean input image x with the ground-
truth label y, the attacker’s goal is to craft an adversarial ex-
ample xadv = x + δ that can mislead the victim model, i.e.,
f (xadv ; θ) ̸= y, where δ represents the adversarial perturba-
tion. To ensure the stealth of the attack, the adversarial per-
turbation should satisfy the Lp-norm constraint ∥δ∥p ≤ ϵ.
We follow previous studies [33, 36, 40], employing the L∞-
norm for constraints. Therefore, adversarial attack can be
expressed as the following optimization problem:
arg max
xadv
J(xadv , y; θ), s.t.∥δ∥∞ ≤ ϵ, (1)
where J(·) represents the loss function. We use
cross-entropy loss function consistent with other input
transformation-based methods [19, 33, 36]. For the one-
step adversarial attack FGSM, it can be expressed using the
following formula:
xadv = x + ϵ · sign(∇xJ(xadv , y; θ)), (2)
where sign(·) is the sign function, which represents the di-
rection of the gradient used as the adversarial perturbation.
Furthermore, for the iterative version of FGSM, known as
I-FGSM, with a step size denoted as α, the middle iteration
can be expressed as follows:
xt adv = clipx,ϵ(xt−1 adv + α · sign(∇xt−1 adv J(xt−1 adv , y; θ))), (3)
where clip(·) represents the pixel clip function, which con-
strains the perturbation. MI-FGSM, combined with input
transformation-based attack method, can be expressed us-
ing the following formula:
gt = µ · gt−1 +
∇xt−1 adv J(T (xt−1 adv ), y; θ)
∥∇xt−1 adv J(T (xt−1 adv ), y; θ)∥1 ,
xt adv = clipx,ϵ(xt−1 adv + α · sign(gt)),
(4)
where g0 = 0, µ is the decay factor, and T (·) is the trans-
formation operator from input transformation-based attack.
In MI-FGSM, T (·) is the identity mapping. Given that MI-
FGSM effectively escapes local optima [6], the proposed
method will be integrated into this framework.
3.2. Motivation
For the image classification task, the models exhibit spatial
invariance [14], allowing a well-trained model to classify
objects correctly regardless of their position in the image.
This is the same as human perception. Considering that
the end of DNNs typically consists of fully connected lay-
ers, features extracted from inputs in different positions are
likely to be similar. Some work [24, 44] have proven that
even though the structures and parameters of different mod-
els are not the same, the features extracted by the models
often possess the same characteristics.
From this premise, we assert that, in a well-trained
model, the weights associated with the input image class
also exhibit spatial invariance. This means that there are
diverse behavioral patterns of DNNs at different positions.
However, existing work overlook this point. Most of the
work do not change the position of the correct object in the
image. Therefore, in the input space, the behavioral pat-
terns at many positions have not been activated. This means
that the adversarial perturbations obtained only contain the
behavioral pattern of a single position, while ignoring the
behavior patterns at other positions.
In this work, we aim to activate diverse behavioral pat-
terns of a single model across spatial positions. Specifically,
we achieve this through image transformation. With a spe-
cific image transformation method, we hope that the adver-
sarial perturbations can contain various behavioral patterns
at different spatial positions to enhance the effectiveness.
Meanwhile, some work [19, 33] on adversarial attacks have
also demonstrated that the remarkable common character-
istics extracted from different models have a greater impact
on the transferability of adversarial examples. Based on the
analysis, we activate diverse behavioral patterns at different
positions to find as many common characteristics as possi-
ble, so as to enhance the adversarial transferability.
3.3. Spatial Invariance Diversity
When designing the method of image transformation, the
semantic information of the image should be ensured to
remain unchanged. For instance, the four limbs of a cat
should be positioned below its body. This is also consis-
tent with human perception. Therefore, when utilizing the
spatial invariance of the models, the basic structure of the
image should not be altered. On this basis, we choose
two methods to change the position of the content of the
image category. One is random image padding, and the
other is image flipping. In this paper, we do not consider
1425
(a) Raw image.
 (b) Linear fusion image.
(c) Frequency fusion image.
 (d) Transformed image.
Figure 2. The raw and transformed images using proposed input
transformation method SID.
changing the size of the image because the size of the in-
put image for some models is fixed. Therefore, we perform
downsampling on the image and then conduct random im-
age padding. To make use of the multi-scale information,
we correlate the downsampling ratio of the image with the
number of intermediate iterations.
Assuming the image is randomly transformed N times,
the downsampling ratio for the transformation can be ex-
pressed as (1 − β · n N ), where n represents the current it-
eration number, and the range of β is restricted to between
0 and 1. As the number of iterations increases, the ratio
gradually decreases, meaning that the image size also de-
creases. During the middle iterations, the transformed im-
age exhibits multi-scale features. This approach helps to
activate the different types of behavioral patterns of the sur-
rogate model in different scales and positions.
For the image flipping, there are two situations depend-
ing on the content of the image. One situation is that the
content of the image is not in the central position. In this
case, the image flipping operation will change the position
of the image, which is consistent with our starting point.
The other situation is that the content is right in the center of
the image. In this case, although the image flipping does not
change the position of the content, it still activates different
behavioral patterns of the model. According to the experi-
ment, we find that the improvement of the transferability of
adversarial examples by vertical flipping is not as good as
that by horizontal flipping. The experiments in work [36]
also prove this point. Therefore, in the implementation, we
choose horizontal flipping. As shown in Figure 2, we ran-
domly flip the image and image blocks for more behavioral
patterns.
3.4. Local Image Fusion
We find that, in previous work, the adversarial perturbations
obtained usually contain only one behavioral pattern of the
model, because the image contains only an object of the
correct class. We consider this approach to be inefficient.
To further utilize the property of spatial invariance to obtain
more effective adversarial perturbations, we propose local
image fusion to make the perturbations contain more be-
havioral patterns. As shown in Figure 2b and Figure 2c, we
fuse the image itself, through the designed method, at ran-
dom positions of the original image. This approach has two
advantages. Firstly, a single image contains the content of
the correct class in multiple positions, so that the adversar-
ial perturbation obtained by enhancing the image contains
multiple behavioral patterns. Secondly, the local image fu-
sion does not destroy the original structure of the image,
ensuring that the semantic information remains unchanged
and guaranteeing the usability of the perturbation. Specifi-
cally, we design two types of local image fusion methods:
linear fusion and frequency fusion.
To ensure the use of two different fusion methods in a
single image, we adopt the image block strategy. Specifi-
cally, the image is divided into k×k blocks. For each block,
there exists a probability 1 − p of retaining its original state,
while with a probability of p, one of the two fusion meth-
ods is randomly selected and applied. For linear fusion, we
downsample the input image to match the dimensions of the
local image block and then perform a linear combination of
the local image block and the rescaled image:
xlinear =ω · xrescale + (1 − ω) · xblock,
s.t.0 ≤ ω ≤ 1, (5)
where ω is the weight for the linear fusion, xrescale is
the rescaled input image, xblock is the local image block,
xlinear is the linear fusion image block. The linear fusion
image is shown in Figure 2b. For frequency fusion, we also
rescale the input image to match the dimensions of the im-
age blocks. Then we combine the low-frequency content
of the image block with the high-frequency content of the
rescaled image:
xf requency = IDCT (HP (DCT (xrescale))
+LP (DCT (xblock))), (6)
where DCT (·) is discrete cosine transform, IDCT (·) is in-
verse discrete cosine transform, HP (·) is the high-pass fil-
ter, LP (·) is the low-pass filter, xf requency is the frequency
1426
Algorithm 1 Spatial Invariance Diversity
Input: A classifier f with parameters θ; a clean input im-
age x with ground-truth label y; the number of iteration
T ; the maximum range of the perturbation ϵ; the num-
ber of image transformation N ; the decay factor µ; the
weight of downsampling factor β; the number of image
blocks k; the probabilities of image block fusion p; the
weight of linear fusion ω.
Output: The adversarial example xadv ;
1: α = ϵ/T, g0 = 0, x0 adv = x;
2: for t = 1 → T do
3: for n = 1 → N do
4: Get transformation output:
x′ i = T (xt adv , β, n, k, p, ω)
5: Calculate gradient: g′ i = ∇xt adv J(x ′ i, y; θ)
6: end for
7: Calculate average gradient: g′ = 1 N ∑N i=1 g′ i
8: Update the momentum: gt = µ · gt−1 + g′ ∥g′ ∥1
9: Update the adversarial example:
xt adv = clipx,ϵ(xt−1 adv + α · sign(gt))
10: end for
11: return xT adv .
fusion image block. The frequency fusion image is shown
in Figure 2c.
By fusing global information with the local image
blocks, the enhanced images activate as many behavioral
patterns of the surrogate model related to the input images
as possible. Furthermore, regardless of the fusion method
used, we strive to retain the consistency of the global image
while embedding information, ensuring that its semantic
content remains unchanged. For simplicity, we denote the
transformation methods introduced in Sec. 3.3 and Sec. 3.4
with the following notation:
xaug = T(x, β, n, k, p, ω), (7)
where xaug is the transformed image, and T (·) is the final
transformation method. The transformed image is shown in
Figure 2d. We integrate Equation (7) into MI-FGSM and
summarize the algorithm in Algorithm 1.
```

## 原文图表

![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](assets/page-04-image-02.png)
![page-04-image-03.png · PDF 第 4 页](assets/page-04-image-03.png)
![page-04-image-04.png · PDF 第 4 页](assets/page-04-image-04.png)

<!-- pdf-extraction:end -->
