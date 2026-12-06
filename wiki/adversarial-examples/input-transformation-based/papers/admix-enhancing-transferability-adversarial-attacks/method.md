---
type: Input transformation-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Admix: Enhancing the Transferability of Adversarial Attacks'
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
In this section, we first provide details of several adver-
sarial attacks for enhancing the transferability to which our
method is most related. Then we introduce the proposed
Admix attack method and highlight the difference between
the proposed admix operation and the existing mixup [41]
operation designed for standard training.
3.1. Attacks for Enhancing the Transferability
Let X be the set of all digital images under consideration
for a given learning task, Y ∈ R be the output label space
and Bϵ(x) = {¯x : ∥x − ¯x∥p ≤ ϵ} denote the ℓp-norm
ball centered at x with radius ϵ. Given a classifier f (x; θ) :
x ∈ X → y ∈ Y that outputs label y for the prediction
of input x with model parameters θ, the goal of adversarial
attack is to seek an example xadv ∈ Bϵ(x) that misleads
the target classifier f (x; θ) ̸= f (xadv ; θ). To align with
previous works, we focus on ℓ∞-norm in this work.
Fast Gradient Sign Method (FGSM) [7] crafts adver-
sarial example by adding perturbation in the gradient direc-
tion of the loss function J(x, y; θ) as follows:
xadv = x + ϵ · sign(∇xJ(x, y; θ)),
where sign(·) denotes the sign function and ∇xJ(x, y; θ) is
the gradient of the loss function w.r.t. x.
Iterative Fast Gradient Sign Method (I-FGSM) [11] is
an iterative version of FGSM by adding a small perturbation
with step size α in the gradient direction at each iteration:
xadv t+1 = xadv t + α · sign(∇xadv t J(xadv t , y; θ)), xadv 0 = x.
Momentum Iterative Fast Gradient Sign Method
(MI-FGSM) [4] integrates the momentum term into I-
FGSM and exhibits better transferability. The update pro-
cedure can be summarized as:
gt = µ · gt−1 +
∇xadv t J(xadv t , y, ; θ)
∥∇xadv t J(xadv t , y, ; θ)∥1 ,
xadv t+1 = xadv t + α · sign(gt).
Diverse Input Method (DIM) [38] is the first input
transformation based attack which firstly resizes the input
image to an r × r × 3 image where r is randomly sam-
pled from [299, 330) with a given probability p and pads
the resized image into 330 × 330 × 3. Then DIM feeds the
transformed image to DNNs for gradient calculation.
Translation-Invariant Method (TIM) [5] calculates
the average gradient on a set of translated images for the up-
date. To further improve the efficiency, TIM approximately
calculates the gradient by convolving the gradient of the un-
translated image with a predefined kernel matrix instead of
computing the gradient on a set of images.
Scale-Invariant Method (SIM) [18] discovers the scale
invariance property of DNNs and calculates the average gra-
dient over the scaled copies of the input for update:
¯gt+1 = 1 m
m−1∑
i=0
∇xadv t (J(xadv t /2i, y; θ)),
where m is the number of copies.
3.2. The Admix Attack Method
Lin et al. [18] analogize the adversary generation process
to the neural model training process and the transferability
of crafted adversarial example could be equivalent to the
generalization of the trained model. Under such perspec-
tive, the input transformation could be treated as data aug-
mentation. Various input transformations have been pro-
posed that could boost the adversarial transferability, how-
ever, we observe that all the existing transformations are ap-
plied on the single input image. On the other hand, we ob-
serve that for standard training, mixup, which is a powerful
data augmentation strategy by interpolating two randomly
sampled examples, can effectively improve the model gen-
eralization [41, 32, 40]. This raises an intriguing question,
could we improve the attack transferability by adopting in-
formation from other images for the gradient calculation?
However, as shown in Table 1, we find that directly
applying mixup for the gradient calculation improves the
transferability of crafted adversaries slightly but degrades
the attack performance significantly under white-box set-
ting. The main reason might be two-fold. First, there is
no difference between x and x′ for the mixup which might
adopt too much information from the add-in image x′ for
the gradient calculation of the input x and thus provide in-
correct direction for update. Second, mixup also mixes the
labels which introduces the gradient of other category for
update when x and x′ are not in the same category.
16160
Algorithm 1 The Admix Attack Algorithm
Input: A classifier f with loss function J and a benign ex-
ample x with ground-truth label y
Input: The maximum perturbation ϵ, number of iterations
T and decay factor µ
Input: The number of admixed copies m1 and sampled im-
ages m2, and the strength of sampled image η
Output: An adversarial example xadv ∈ Bϵ(x)
1: α = ϵ/T ; g0 = 0; ¯g0 = 0; xadv 0 = x
2: for t = 0 → T − 1 do:
3: Randomly sample a set X ′ of m2 images from an-
other category
4: Calculate the average gradient ¯gt+1 by Eq. (3)
5: Update the enhanced momentum gt:
gt+1 = µ · gt + ¯gt+1 ∥¯gt+1∥1
6: Update xadv t+1 by applying the gradient sign:
xadv t+1 = xadv t + α · sign(gt+1)
7: end for
8: return xadv = xadv T .
In order to utilize the information of images from other
category without harming the white-box attack perfor-
mance, we propose admix operation that admixes two im-
ages in a master and slave manner. Specifically, we takes the
original image x as the primary image and admixes it with a
secondary image x′ randomly picked from other category:
˜x = γ · x + η′ · x′ = γ · (x + η · x′), (2)
where η = η′/γ, γ ∈ [0, 1] and η′ ∈ [0, γ) control the por-
tion of the original image and the randomly sampled image
in the admixed image respectively. In this way, we can as-
sure that the secondary image x′ always occupies a smaller
portion in ˜x. Note that we do not mix the labels, but instead
use the original label of x for ˜x.
With the above analysis, we propose an Admix attack
method to improve the attack transferability, which calcu-
lates the average gradient on a set of admixed images {˜x}
of the input x by changing the value of γ or picking the
add-in image x′ from different categories in Eq. (2).
¯gt+1 = 1 m1 · m2 ∑ x′ ∈X ′ m1 −1∑ i=0 ∇xadv t J(γi·(xadv t +η·x′), y; θ),
(3)
where m1 is the number of admixed images for each x′ and
X ′ denotes the set of m2 randomly sampled images from
other categories. Note that when η = 0, Admix will degen-
erate to SIM [18]. The proposed Admix could be integrated
mixup admix
mixed image admixed image
sampled image origininput image
Figure 1: Illustration of the mechanisms in the input space
of mixup and admix. x denotes the input image and x′ the
randomly sampled image. x0 denotes the origin where all
pixel values are 0s and ˜x is a possible transformed image.
The green line and green triangle denotes all the possible
transformed images by mixup and admix, respectively.
with any gradient-based attacks and other input transfor-
mation methods except for SIM. We summarize the algo-
rithm of Admix integrated into MI-FGSM (denoted as Ad-
mix without ambiguity in the following) in Algorithm 1.
3.3. Differences between Admix and Mixup
For the two operations, admix and mixup [41], they both
generate a mixed image from an image pair, x and x′. Here
we summarize their differences as follows:
• The goal of mixup is to improve the generalization of the
trained DNNs while admix aims to generate more trans-
ferable adversarial examples.
• The mixup treats x and x′ equally and also mixes the la-
bel of x and x′. In contrast, admix treats x as the pri-
mary component and combines a small portion of x′, at
the same time maintains the label of x.
• As depicted in Figure 1, mixup linearly interpolates x and
x′ while admix does not have such constraint, leading to
more diversed transformed images.
```

## 原文图表

![fig1-mixup-admix.png · PDF 第 4 页](assets/fig1-mixup-admix.png)

<!-- pdf-extraction:end -->
