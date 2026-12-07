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
  at: '2026-12-07T07:44:22+00:00'
paper_title: Frequency Domain Model Augmentation for Adversarial Attack
section: method
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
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
In this section, we first give the basic definition of our task in Sec. 3.1, and then
introduce our motivation in Sec. 3.2. Based on the motivation, we provide a de-
tailed description of the proposed method - Spectrum Transformation (Sec. 3.3).
Finally, we introduce our overall attack algorithm in Sec. 3.4.
3.1 Preliminaries
Formally, let fθ : x → y denotes a classification model, where θ, x and y indicate
the parameters of the model, input clean image and true label, respectively. Our
goal is to craft an adversarial perturbation δ so that the resulting adversarial
example x′ = x + δ can successfully mislead the classifier, i.e., fθ (x′) ̸= y (a.k.a.
non-targeted attack). To ensure an input is minimally changed, an adversarial
example should be in the ℓp-norm ball centered at x with radius ϵ. Following
previous works [4,53,5,10,46,47,9], we focus on the ℓ∞-norm in this paper. There-
fore, the generation of adversarial examples can be formulated as the following
optimization problem:
arg max
x′
J(x′, y; θ), s.t. ∥δ∥∞ ≤ ϵ, (1)
where J(x′, y; θ) is usually the cross-entropy loss. However, it is impractical to
directly optimize Eq. 1 via the victim model fθ under the black-box manner
because its parameter θ is inaccessible. To overcome this limitation, a common
practice is to craft adversarial examples via the accessible substitute model fϕ
6 Y.Long et al.
and relying on the transferability to fool the victim model. Taking I-FGSM [18]
as an example, adversarial examples at iteration t + 1 can be expressed as:
x′ t+1 = clipx,ϵ{x′ t + α · sign ( ∇x′ t J (x′ t, y; ϕ) ) }, (2)
where clipx,ϵ(·) denotes an element-wise clipping operation to ensure x′ ∈ [x −
ϵ, x + ϵ], and α is the step size.
3.2 Spectrum Saliency Map
In order to effectively narrow the gap between models, it is important to un-
cover the essential differences between them. Recently, various attack meth-
ods [12,18,4,53,5,10,60,22,45,46] have been proposed to boost the transferability
of adversarial examples. Among these algorithms, model augmentation [22] is
one of the most effective strategies. However, existing works (e.g., [5,22]) usu-
ally augment substitute models by applying loss-preserving transformations in
the spatial domain, which might ignore essential differences among models and
reduce the diversity of substitute models. Intuitively, different models usually
focus on similar spatial regions of each input image since location of key objects
in images is fixed. By contrast, as demonstrated in previous work [48,54,44], dif-
ferent models usually rely on different frequency components of each input image
when making decisions.
Motivated by this, we turn to explore correlations among models from a
perspective of frequency domain. Specifically, we adopt DCT to transform input
images x from the spatial domain to the frequency domain. The mathematical
definition of the DCT (denoted as D(·)4 in the following) can be simplified as:
D(x) = AxAT, (3)
where A is an orthogonal matrix and thus AAT is equal to the identity matrix
I. Formally, low-frequency components whose amplitudes are high tend to be
concentrated in the upper left corner of a spectrum, and high-frequency com-
ponents are located in the remaining area. Obviously, the pattern of frequency
domain is more fixed compared with diverse representations of images in spatial
domain (more visualizations can be found in supplementary Sec. D.1). There-
fore, we propose a spectrum saliency map Sϕ to mine sensitive points of different
models fϕ, which is defined as:
Sϕ = ∂J(DI (D(x)), y; ϕ) ∂D(x) , (4)
where DI (·) denotes the IDCT which can recover the input image from frequency
domain back to spatial domain. Note that both the DCT and the IDCT are
lossless, i.e., DI (D(x)) = ATD(x)A = x.
From the visualization result of Sϕ shown in Figure 1, we observe that fre-
quency components of interest usually varies from model to model. Hence, the
spectrum saliency map can serve as an indicator to reflect a specific model.
4In the implementation, DCT is applied to each color channel independently.
Frequency Domain Model Augmentation for Adversarial Attack 7
3.3 Spectrum Transformation
The analysis above motivates us that if we can simulate augmented models with
a similar spectrum saliency map to victim model, the gap between the substitute
model and victim model can be significantly narrowed and adversarial examples
can be more transferable.
Lemma 1. Assume both B1 and B2 are n-by-n matrix and B1 is invertible,
then there must exist an n-by-n matrix C that can make B1 × C = B2.
Lemma 1 shows that it is possible to make two matrices (note the essence
of spectrum saliency map is also a matrix) equal in the form of a matrix trans-
formation. However, the spectrum saliency map of vicitm model is usually not
available under black-box setting. Moreover, spectrum saliency map of substi-
tute model is high-dimensional and not guaranteed to be invertible. To tackle
this problem, we propose a random spectrum transformation T (·) which decom-
poses matrix multiplication into matrix addition and Hadamard product to get
diverse spectrums. Specifically, in combination with the DCT/IDCT, our T (·)
can be expressed as:
T (x) = DI ((D(x) + D(ξ)) ⊙ M ), (5)
= DI (D(x + ξ) ⊙ M ) (6)
where ⊙ denotes Hadamard product, ξ ∼ N (0, σ2I) and each element of M ∼
U (1 − ρ, 1 + ρ) are random variants sampled from Gaussian distribution and Uni-
form distribution, respectively. In practice, common DCT/IDCT paradigm [6,19],
i.e., splitting the image into several blocks before applying DCT, not works well
for boosting transferability (see the ablation study for experimental details).
Therefore, we apply DCT on the whole image in our experiments and visualiza-
tion of transformation outputs can be found in supplementary Sec. D.2.
Formally, T (·) is capable of yielding diverse spectrum saliency maps (we
also provide proof in supplementary Sec. A) which can reflect the diversity of
substitute models, and meanwhile, narrowing the gap with the victim model. As
illustrated in Figure 1, previously proposed transformations [22,46] in the spatial
domain (i.e., (b & c)) is less effective for generating diverse spectrum saliency
maps, which may lead to a weaker model augmentation. In contrast, with our
proposed spectrum transformation, resulting spectrum saliency map (i.e., (a))
can cover almost all those of other models.
3.4 Attack Algorithm
In Sec. 3.3, we have introduced our proposed spectrum transformation. This
method could be integrated with any gradient-based attacks. For instance, in
combination with I-FGSM [18] (i.e., Eq. 2), we propose the Spectrum Simulation
Iterative Fast Gradient Sign Method (S2I-FGSM). The algorithm is detailed in
Algorithm 1. Technically, our attack can be mainly divided into three steps. First,
in lines 3-6, we apply our spectrum transformation T (·) to the input image x′ t so
that the gradient g′ i obtained from the substitute model is approximately equal
8 Y.Long et al.
Algorithm 1: S2I-FGSM
Input : A classifier f with parameters ϕ; loss function J; a clean image x
with ground-truth label y; iterations T ; L∞ constraint ϵ; spectrum
transformation times N ; tunning factor ρ; std σ of noise ξ.
Output: The adversarial example x′
1 α = ϵ/T , x′ 0 = x
2 for t = 0 → T − 1 do
3 for i = 1 → N do
4 Get transformation output T (x′ t) using Eq. 6
5 Gradient calculate g′ i = ∇x′ t J(T (x′ t), y; ϕ)
6 end
7 Average gradient: g′ = 1 N ∑N i=1 g′ i
8 x′ t+1 = clipx,ϵ {x′ t + α · sign(g′)}
9 x′ t+1 = clip(x′ t+1, 0, 1)
10 end
11 x′ = x′ T
12 return x′
to the result obtained from a new model, i.e., model augmentation. Second, in
line 7, we average N augmented models’ gradients to obtain a more stable update
direction g′. Finally, in line 8, we update adversarial examples x′ t+1 of iteration
t + 1. In short, the above process can be summarised in the following formula:
x′ t+1 = clipx,ϵ{x′ t + α · sign( 1 N
N∑
i=1
∇x′ t J(T (x′ t), y; ϕ))}. (7)
The resulting adversarial examples are shown in Figure 2. Compared with I-
FGSM [18] and SI-FGSM [22], our proposed S2I-FGSM can craft more threat-
ening adversarial examples for fooling black-box models.
```

<!-- pdf-extraction:end -->
