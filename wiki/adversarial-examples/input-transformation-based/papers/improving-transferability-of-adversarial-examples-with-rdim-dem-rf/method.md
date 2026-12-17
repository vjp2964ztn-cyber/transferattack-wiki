---
type: Input transformation-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble
  and Region Fitting
section: method
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2112.06011v1
  title: Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble
    and Region Fitting
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
3 Methodology
Given an input example X which we call a clean example, and it can be correctly
classiﬁed to the ground-truth label ytrue by deep model f(·) to f(X) = ytrue.
It is possible to construct two types of adversarial examples to attack model
f(·) by adding diﬀerent adversarial perturbations to the clean example X. In
non-targeted attack, an adversarial example X adv is generated with the ground-
truth label ytrue to mistaken the model as f(X adv ) ⁄= ytrue. In targeted attack,
a targeted adversarial example X adv is classiﬁed to the speciﬁed target class
ytarget as f(X adv ) = ytarget, where ytarget ⁄= ytrue. In the standard case, in order
to generate indistinguishable adversarial example X adv , the distortion between
adversarial example X adv and clean example X is measured as Lp norm of the
adversarial noise as
‖‖X adv −X ‖‖ p ≤ε, where p could be 0, 1, 2, ∞, and ε is the
size of the adversarial perturbation.
3.1 Gradient-Based Attack Methods
In this subsection, we present a brief introduction of the family of the gradient-
based attack methods.
Fast Gradient Sign Method (FGSM) [11] generates an adversarial exam-
ple X adv by maximizing the loss function J ( X adv ,ytrue ) of a pre-trained DNN.
FGSM can eﬃciently craft an adversarial example as
X adv = X + ε·sign (∇X J (X,ytrue)) , (1)
6 J. Zou et al.
where ∇X J (·,·) computes the gradient of the loss function w.r.t. X, sign (·) is
the sign function, and ε is the required scalar value that basically restricts the
L∞ norm of the perturbation.
Iterative Fast Gradient Sign Method (I-FGSM) [14] applies FGSM mul-
tiple times with a small steps size α, while FGSM generates an adversarial ex-
ample by taking a single large step in the direction. The basic iterative method
(BIM) [14] starts with X adv 0 = X, and iteratively computes as
X adv t+1 = X adv t + α·sign ( ∇X adv t J ( X adv t ,ytrue )) , (2)
where X adv t denotes the adversarial example generated at the t-th iteration, and
X adv 0 = X.
Momentum Iterative Fast Gradient Sign Method (MI-FGSM) [8] en-
hances the transferability of adversarial examples in black-box attacks and main-
tains the success rates in white-box attacks. The updating procedures are
gt+1 = µ·gt +
∇X adv t J
(
X
adv
t ,ytrue
)
‖‖‖∇X adv t J ( X adv t ,ytrue )‖‖‖ 1 , (3)
X
adv
t+1 = X
adv
t + α·sign (gt+1), (4)
where gt denotes the accumulated gradient at the t-th iteration, and µ is the
decay factor of gt.
Nesterov Iterative Fast Gradient Sign Method (NI-FGSM) [17] in-
tegrates Nesterov accelerated gradient into gradient-based attack methods to
avoid the “missing” of the global maximum as
X nes t = X adv t + α·µ·gt, (5)
gt+1 = µ·gt +
∇X adv t J (X nes t ,ytrue)‖‖‖∇X adv t J (X nes t ,ytrue) ‖‖‖ 1 , (6)
X adv t+1 = X adv t + α· sign (gt+1). (7)
Diverse-Inputs Method (DIM) [32] generates adversarial examples by ap-
plying the random transformation to input examples at each iteration where the
transformation function T (X adv t ,p) is
T (X adv t ,p) =
{T (X adv t ) with probability p
X adv t with probability 1-p (8)
Translation-Invariant Method (TIM) [9] uses a set of translated images
to form an adversarial example as
X adv t+1 = ∑ i,j Tij (X adv t ),
s.t. ‖X adv t −X real‖∞≤ϵ, (9)
where Tij (X adv t ) denotes the translation function that respectively shifts input
X adv t by i and j pixels along the two-dimensions.
Improving the Transferability with RDIM, DEM and RF 7
Algorithm 1 RDIM
Input: An example X; the original size S; the diversity scale S1.
Output: A diverse example X d.
1: a∼ Unif (S,S1); // get the random size a
2: X r = resize (X, (a,a)); // resize the input image to the random size a
3: H = S1 −a; // get the padding size H
4: top,left∼ Unif (0,H); // get the random top and left padding size
5: bottom = H−top,right = H−left; // get the bottom and right padding size
6: X p = padding (X r , (top,bottom,left,right)); // get the padding image X p
7: Return X d = resize (X p, (S,S)). // resize the padding image to the original size
3.2 Observation Analyses
Our simple observations are shown in Fig. 2 and Fig. 3. TIM fails to blur an
image with vertical and horizontal stripes, while the gradients of a diverse input
have many vertical and horizontal stripes. Intuitively, DIM can alleviate the
loss of gradient information caused by Gaussian blur, and thus generate more
transferable adversarial examples. We present the analyses as follow:
1. Compared with the normal size (299 × 299 × 3), the input of DIM is a larger
example (S1 ×S1 × 3, where S1 > 299), which leads to the deviation of the
model output. DIM does not resize the diverse inputs to the original size
after the process. Hence, diversity scale of DIM is limited to 330 to avoid
the vast size diﬀerence between the original inputs and the diverse inputs.
Additionally, the probability p of DIM also limits the diversity.
2. TIM can be considered as a Gaussian blur process and cause the loss of
gradient information. Lin et al. [17] show that TIM with a smaller kernel is
better in multi-model attack. In this paper, we ﬁnd another way to alleviate
the loss of gradient information. Gaussian blur cannot blur an image with
vertical and horizontal stripes while RDIM ﬁlls this gap.
3. Multi-group of gradients with diﬀerent diversity scales can satisfy the need
of TIM for blurring images with diﬀerent types of stripes.
4. DIM divides the gradient information into many regions, and Gaussian Filter
with large kernel may blur image edges. The two characteristics of these two
methods indicate that region ﬁtting plays a more important role than value
ﬁtting in adversarial example generation.
3.3 Resized-Diverse-Inputs Method
Based on the analyses above, we propose a resized-diverse-inputs method
(RDIM) that is more suitable for the internal relationship with TIM [9]. Com-
pared with DIM, RDIM removes the transformation probability p, sets a much
larger diversity size and ﬁnally resizes the diverse inputs to the original size at
each iteration. These three improvements of RDIM correspond to the ﬁrst two
analyses in Sec. 3.2. The algorithm of the RDIM is presented in Algorithm 1.
8 J. Zou et al.
Fig. 4. Visualization of perturbations respectively generated with value ﬁtting (the
ﬁrst row) and region ﬁtting (the second row) in ten iterations. The value ﬁtting cannot
craft perturbations with detailed texture in the ﬁrst four iterations
3.4 Diversity-Ensemble Method
For multi-scale setting, we also propose a diversity-ensemble method (DEM),
the multi-scale version of RDIM, to improve the transferability of adversarial
examples. Inspired by the third analysis in Sec. 3.2, we propose DEM, which
generates multi-scale gradients with diﬀerent numbers of vertical and horizontal
stripes for TIM. DEM can satisfy the need of TIM for blurring images with
diﬀerent types of stripes. Similar to the ensemble-in-logits method [8], we fuse
the logits of K diversity scales as
l (X) =
∑K
k=1
ωkl (T (X,Sk)), (10)
where l (T (X,Sk)) denotes the logits of resized diverse inputs with kth scale, ωk
denotes the ensemble weight with ωk ≥ 0 and ∑K k=1 ωk = 1.
3.5 Region Fitting
TIM can be considered as a Gaussian blur process with a large kernel (15 × 15)
for gradients while DIM divides the gradients into many regions. These two
methods for gradients mainly process the pixel region while normal iterative
methods ﬁt pixel value iteratively. Hence, we transform value ﬁtting into region
ﬁtting across iterations. Compared with the updating procedure Eq. (7), region
ﬁtting can be expressed as
X adv t+1 = Clipε { X adv t + ε· sign (gt+1) } . (11)
The diﬀerence between Eq. (7) and Eq. (11) across iterations is that we
change α into ε. Eq. (7) iteratively increases the perturbation size with step
size α, and ﬁnally makes the perturbation size reach ε. Eq. (11) makes the
perturbation size reach ε at each iteration, and generates adversarial examples
to meet the L∞ norm bound by clipping function. Dong et al. [9] show that the
Improving the Transferability with RDIM, DEM and RF 9
Algorithm 2 RF-DE-TIM
Input: A clean example X and ground-truth label ytrue; the logits of K diversity scales
l (T (X,S1)) ,l (T (X,S2)) ,...,l (T (X,SK )); ensemble weights ω1,ω2,...,ωk ;
Input: The perturbation size ε; iterations T and decay factor µ.
Output: An adversarial example X adv .
1: α = ε/T ;
2: g0 = 0; X adv 0 = X;
3: for t = 0 to T − 1 do
4: Input X adv t ;
5: Get logits l
(
X adv t ) by Eq. (10); // fuse the logits of K diversity scales
6: Get the gradient ∇X J
(
X adv t ,ytrue ) ;
7: Process the gradient by W ∗∇X J
(
X adv t ,ytrue ) ; // Gaussian blur for gradient
8: Update gt+1 by Eq. (6); // accumulate the gradient
9: Update X adv t+1 by Eq. (11); // apply the region ﬁtting
10: Return X adv = X adv t .
classiﬁers rely on diﬀerent discriminative regions for predictions. Region Fitting
can accelerate the process of searching the discriminative regions as shown in
Fig. 4.
We summarize RF-DE-TIM (the combination of TIM, RDIM, DEM, region
ﬁtting and MI-FGSM) in Algorithm 2.
```

## 原文图表

![page-08-image-01.png · PDF 第 8 页](assets/page-08-image-01.png)

<!-- pdf-extraction:end -->
