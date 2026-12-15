---
type: Input transformation-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T07:22:45+00:00'
paper_title: Structure Invariant Transformation for better Adversarial Transferability
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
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
In this section, we introduce our motivation, provide a
detailed description of the proposed SIA, and highlight the
difference between SIA and AutoAugment.
TIM DIM SIM SSA Admix
Transferability 57.4 77.6 79.3 80.6 83.6
LPIPS 0.25 0.43 0.48 0.54 0.73
Table 1: The transferability of TIM, DIM, SIM, Admix,
SSA, and similarity between 1, 000 images and the trans-
formed images evaluated by LPIPS. The transferability is
evaluated by the attack success rate of Inception-v3 on the
adversarial examples generated on ResNet-18 .
3.1. Motivation
Since Xie et al. [64] found that transforming the image
by random resizing and padding before gradient calculation
can generate more transferable adversarial examples, vari-
ous input transformation based attacks are proposed to fur-
ther improve transferability. As shown in Fig. 1, the input
transformation (e.g., DIM [64] vs. Admix [55]) with better
transferability tends to bring more obvious visual change to
the input image. This inspires us with a new assumption:
Assumption 1 Without harming the semantic information,
the more diverse the transformed image is, the better trans-
ferability the adversarial examples have.
To validate this hypothesis, we utilize the learned percep-
tual image patch similarity (LPIPS) [79] to evaluate the se-
mantic similarity between the benign samples and the trans-
formed images:
LPIPS(x, ˆx) = 1 H × W ∑ l ∑ h,w ∥zl h,w − ˆzl h,w∥2 (1)
where zl and ˆzl are the extracted feature from l-th layer
of SqueezeNet [22] with x and ˆx as input, respectively. A
smaller LPIPS value indicates better similarity between the
two images. The semantic similarity between the raw im-
ages and transformed images by DIM, TIM, SIM and Ad-
mix are summarized in Tab. 1. As we can see, the similarity
decreases when the transferability of attack increases be-
cause the transformed images are more diverse. Moreover,
as shown in Fig. 1, such diverse images are significantly
different from the raw images, which introduces instability
when calculating the gradient. Hence, the more powerful
input transformation based attack needs to calculate the gra-
dient on multiple transformed images to eliminate the insta-
bility. For instance, DIM utilizes single image, SIM adopts
5 images, while the SOTA Admix/SSA takes 15/20 images.
The relation between the diversity of transformed images
and transferability inspires us to generate more diverse im-
ages for gradient calculation so that we can craft more trans-
ferable adversarial examples. In this work, we apply various
input transformations on different blocks of a single input
image to obtain more diverse images, detailed in Sec. 3.2.
4609
Raw VShift HShift VFlip HFlip Rotate Scale Add Noise Resize DCT Dropout
Table 2: The raw and transformed images using various transformations adopted by SIA (See details in Appendix A).
Raw Image
 Scale
 Block Scale
Figure 2: The randomly sampled raw image and its trans-
formed images by scaling on the full image and 3×3 blocks.
3.2. Structure Invariant Attack
Considering the limited number of the existing image
transformations, we first investigate that how to generate
a more diverse image using a single transformation? With-
out loss of generality, we take scale as an example, which is
the base operation of SIM [32] (also a particular case of Ad-
mix [55]). As shown in Fig. 2, scaling the image changes its
intensity uniformly on all the pixels, resulting in limited di-
verse images, which is also validated in Tab. 1. To improve
the diversity of scaled images, we scale the image with dif-
ferent factors for different parts. Specifically, we randomly
split the image into several image blocks and independently
scale each image block with different scaled factors. As
illustrated in Fig. 2, scaling the image blocks can bring a
much more diverse transformed image while humans can
still catch the visual information from the image. To ex-
plain why such image does not confuse humans, we define
the structure of image as follows:
Definition 1 (Structure of Image). Given an image x,
which is randomly split into s × s blocks, the relative re-
lation between each anchor point is the structure of image,
where the anchor point is the center of the image block.
We argue that the structure of image depicts important se-
mantic information for human recognition. For instance,
the dog’s body should be between its head and tail, while
its legs should be under its body. Scaling the image blocks
with various factors does not change the structure of image
so that the generated image can be correctly recognized by
humans as well as deep models.
In summary, transforming the image blocks does not
harm the recognition but crafts more diverse images, which
is of great benefit to improve transferability. To further
Algorithm 1: Structure Invariant Attack
Input: Classifier f (·) with the loss function J; The
benign sample x with ground-truth label y;
The maximum perturbation ϵ, number of
iterations T and decay factor µ; Splitting
number s; Number of transformed images N
Output: An adversarial example.
1 α = ϵ/T, g0 = 0, xadv 0 = x
2 for t = 0 → T − 1 do
3 Constructing a set X of N transformed images
using SIT
4 Calculating the average gradient on X :
¯gt+1 = 1 N ∑ xi ∈X ∇xJ(xi, y) (2)
5 Updating the momentum:
gt+1 = µgt + ¯gt+1 ∥¯gt+1∥1 (3)
6 Updating the adversarial example:
xadv t+1 = Clip(xadv t + α · sign(gt+1), 0, 1) (4)
7 return xadv T
boost the diversity of transformed images, we apply various
image transformations to different image blocks, where the
adopted transformations are summarized in Tab. 2. To avoid
information loss, we add the constraints on some transfor-
mations. For instance, the rotation can only rotate the image
180◦ to avoid dropping some pixels. We denote such trans-
formation as structure invariant transformation (SIT).
Since SIT can generate more diverse images while main-
taining the critical semantic information, we adopt SIT as
the input transformation to conduct the adversarial attack,
denoted as structure invariant attack (SIA). Instead of di-
rectly calculating the gradient on the input image, SIA cal-
culates the gradient on several images transformed by SIT.
Note that SIA is generally applicable to any gradient-based
attacks. Due to the limited space, we integrate SIA into MI-
FGSM [10] and summarize the algorithm in Algorithm 1.
4610
5HV1HW5HV1HW,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ




D
5HV1HW
5HV1HW5HV1HW,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ




E
5HV1HW
5HV1HW5HV1HW,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ




F
,QFHSWLRQY
5HV1HW5HV1HW,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ




G
5HV1H;W
5HV1HW5HV1HW,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ




H
'HQVH1HW
5HV1HW5HV1HW,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ




I
0RELOH1HW
5HV1HW5HV1HW,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ




J
9L7
5HV1HW5HV1HW,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ




K
6ZLQ
7,0 ',0 '(0 $GPL[ 66$ 6,$
Figure 3: Attack success rates (%) of eight deep models on the adversarial examples crafted on each model by TIM, DIM,
DEM, Admix, SSA, and SIA.
3.3. SIT vs. AutoAugment
Both SIT and AutoAugment [9] leverage several image
transformations to pre-process the images. We summarize
the difference as follows:
• SIT improves the adversarial transferability when attack-
ing the model while AutoAugment boosts the model gen-
eralization during the training process.
• SIT randomly samples the transformation while Au-
toAugment needs to search for a good policy for each
transformation on each dataset.
• SIT applies various transformations on different image
blocks locally but preserves the global structure. On the
contrary, AutoAugment applies two transformations se-
quentially on the image.
• The fine-grained transformations by SIT generate more
diverse images than AutoAugment.
```

## 原文图表

![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](assets/page-04-image-02.png)
![page-04-image-03.png · PDF 第 4 页](assets/page-04-image-03.png)
![page-04-image-04.png · PDF 第 4 页](assets/page-04-image-04.png)
![page-04-image-05.png · PDF 第 4 页](assets/page-04-image-05.png)
![page-04-image-06.png · PDF 第 4 页](assets/page-04-image-06.png)
![page-04-image-07.png · PDF 第 4 页](assets/page-04-image-07.png)
![page-04-image-08.png · PDF 第 4 页](assets/page-04-image-08.png)
![page-04-image-09.png · PDF 第 4 页](assets/page-04-image-09.png)
![page-04-image-10.png · PDF 第 4 页](assets/page-04-image-10.png)
![page-04-image-11.png · PDF 第 4 页](assets/page-04-image-11.png)
![page-04-image-12.png · PDF 第 4 页](assets/page-04-image-12.png)
![page-04-image-13.png · PDF 第 4 页](assets/page-04-image-13.png)

<!-- pdf-extraction:end -->
