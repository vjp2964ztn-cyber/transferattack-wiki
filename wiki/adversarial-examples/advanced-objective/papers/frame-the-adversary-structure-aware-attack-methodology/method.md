---
type: Advanced objective
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Frame the adversary: a structure-aware attack methodology'
section: method
resource: paper.pdf#page=4
sources:
- id: pdf
  resource: paper.pdf#page=4
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2609.31128
  title: 'Frame the adversary: a structure-aware attack methodology'
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=4)

<!-- pdf-extraction:start -->

## 原文

```text
3 Background
Notation. We write F for R or C. We denote with Ψ∗ the conjugate transpose, i.e., Ψ∗ = Ψ T , and
with Ψ+ = (Ψ∗Ψ)−1Ψ∗ the pseudo-inverse (Moore Penrose inverse) of Ψ ∈ CN ×n; the real part of
Ψ is ℜ(Ψ).
Frames vs. orthogonal bases. While orthogonal bases provide elegant data representations, overcom-
plete bases, dubbed frames [8], offer crucial data processing advantages. A frame is an overcomplete
set that spans the ambient space with more vectors than the space’s dimension (cf. Appendix A).
This overcompleteness can be leveraged to design the frame in a flexible fashion, to align with data
geometry. For instance, SF frames are often constructed to match data geometry, hence improving
performance in feature extraction [27], since overcompleteness enables the frame to flexibly capture
localized and oriented patterns [31]. Next, we present operators associated to a frame, and move on to
the representative class of Gabor frames; these will constitute the basis of our adversarial framework.
Definition 1 ([8]). Let (ψi)N i=1, N ≥ n, be a frame in Fn. Then, for x ∈ Fn, the analysis operator
Ψ ∈ FN ×n associated to the frame is defined as Ψx := (⟨x, ψi⟩)N i=1. The Grammian operator
associated to the frame is defined in matrix form as G = ΨΨ∗ ∈ FN ×N .
Remark 2. The analysis operator is injective, while the Grammian is rank deficient whenever N > n,
and reveals intriguing properties of the frame: it reflects the linear dependencies among the frame
elements and thus informs on its algebraic structure. Frames enable lossless data expansions: for any
x ∈ Fn, it holds x = Ψ∗(Ψ∗)+x = Ψ+Ψx, where Ψ+ = (Ψ∗Ψ)−1Ψ∗ is the pseudoinverse of Ψ,
serving as its left-inverse, due to the injectivity of Ψ. Importantly, frame theory is extendable to more
dimensions, e.g., for data x ∈ Rn×n, by using tensor algebra; we give more details on Appendix A.
Given a row-normalized Ψ ∈ FN ×n, its average coherence [5] is defined as
ν(Ψ) = 1 N − 1 max i
⏐⏐⏐⏐ N∑
j=1,j̸=i
⟨ψi, ψj ⟩
⏐⏐⏐⏐, i = 1, . . . , N. (5)
Average coherence relies on the Grammian and reflects a frame’s geometry, by measuring the spread
of the rows within the n-dimensional unit ball: the smaller the coherence, the more spread out the
row vectors. On the contrary, large values of ν(Ψ) pinpoint to geometric degeneracy, e.g., vectors are
poorly distributed on the ambient space, due to the large number of linear dependencies among them.
Definition 3 ([31]). A discrete Gabor frame (DGF) results from SF shifts of a nonzero vector g ∈ Fn.
The shifts are controlled by the Gabor SF parameters α, β > 0, αβ < n, so that the frame elements
are ψk,p,j = exp(2πiβpj/n)g(j − αk), where k = 0, . . . , (n/α) − 1, p = 0, . . . , (n/β) − 1,
j = 0, . . . , n − 1. By creating a grid over p, k, and representing them as a single index i, we obtain
i = 0, . . . , N − 1, where N = n2/αβ, so that we can equivalently write ψk,p,j = ψi,j . Then, the
associated analysis operator is Ψ ∈ CN ×n, whose row elements are ψ∗ i ∈ Cn, i = 0, . . . , N − 1.
We note here that the Gabor parameters α, β crucially affect the representation ability of Ψ [22], and
choosing them respectively is a challenging task [34]. Moreover, by Remark 2, we obtain x = Ψ+Ψx.
Why Gabor frames? Unlike global orthogonal transforms like Fourier/discrete cosine, DGFs provide
a flexible SF data representation [10], with overcompleteness enabling simultaneous localization
4
Algorithm 1: DGF-PGD
Input :Original image x, DGF analysis operator Ψ, attack level ε > 0
Output :Adversarial image xadv
1 Calculate ℜ(MD ) and (ℜ(MD ))−1; initialize δ0
2 for k = 0, . . . , K − 1 do
3 ˜gk = ∇δ L(x + δk , y);
4 δk+1 = ΠCMD
(
δk + γ (ℜ(MD ))−1 ˜gk √
(˜gk )T (ℜ(MD ))−1 ˜gk
)
;
5 xadv = clip(x + δK , 0, 1)
across space, frequency, and orientation, hence rendering them as great candidates for representing
edges and directional patterns that naturally arise in images [16, 27]. This adaptive representation
to structured and overlapping spectral patterns makes overcompleteness particularly important to
the adversarial setting: by expressing attacks in the DGF domain, one can shape them to align with
spectral sensitivities shared across different network architectures. What is more, the close connection
between Gabor representations and visual processing mechanisms [13, 20] helps explain why Gabor
frames induce norms closely related to human perception [6], which spatial-ℓp norms do not; this
further motivates the construction of a DGF-based attack methodology, which we present in Section 4.
4 Main results
Definition 4. For ε > 0 and Ψ ∈ FN ×n being a DGF analysis operator, we say that δ ∈ Fn is
a spatial attack of level ε if ∥δ∥Fn ≤ ε, w.r.t. some norm ∥ · ∥Fn in Fn. Additionally, we say that
w ∈ FN is an admissible frame attack of level ε if ∥w∥FN ≤ ε and w = Ψδ, for some δ ∈ Fn.
Lemma 5 (Proof in Appendix B.1). For δ ∈ Fn and ε > 0, let w = Ψδ ∈ FN , with Ψ ∈ FN ×n
being a DGF analysis operator. If δ ∈ Fn is a spatial attack of level ε, then w = Ψδ is an admissible
frame attack of level ∥Ψ∥opε, where ∥Ψ∥op = max∥δ∥Fn ≤1 ∥Ψδ∥FN . Additionally, if w ∈ FN is
an admissible frame attack of level ε, then δ = Ψ+w is a spatial attack of level ∥Ψ+∥opε, where
∥Ψ+∥op = max∥w∥FN ≤1 ∥Ψ+w∥Fn .
The purpose of Lemma 5 is to show that any admissible attack in the frame domain is induced by a
suitable attack in the spatial domain and vice versa.
Threat model. We operate in a white-box regime, where the adversary has access to the model, input
data and gradients, and the loss function. In Section 5.2, we also evaluate transfer-based black-box
attacks, where adversarial examples crafted on a source model are evaluated on an unseen one. This
combination assesses attack effectiveness, even beyond the source model, addressing (†). Finally, we
introduce a structured, DGF-based perturbation set, whose geometry promotes SF-localized attacks.
Proposed adversarial attack. We are inspired by Zhang et al. [43] and Duan et al. [15], who propose
frequency-based adversarial attacks relying on orthogonal transforms. Similarly, we derive frequency-
based adversarial attacks, yet differentiate our approach in the following ways: a) we operate in the
DGF (non-orthogonal) domain, where the associated analysis operator possesses inherent structure
and offers greater flexibility in the data representation, b) we introduce a maximization problem
over a new set of perturbations, satisfying a weighted-DGF norm constraint. We employ a variant
of projected gradient ascent w.r.t. that set and prove that the associated projection operator yields a
solution to our maximization problem, leading to a principled attack methodology. By Lemma 5, the
attack we derive in the spatial domain induces an attack in the frame domain. We detail our complete
framework below.
Let a classification loss L(·, ·), and choose a DGF-based analysis operator. Then, we transform any
clean image x ∈ Rn in the DGF domain: z = Ψx ∈ CN . For ε > 0, we propose to solve
max
w
L(Ψ+(z + w), y), such that w = Ψδ, ∥w∥D ≤ ε, (6)
where w ∈ CN is an admissible frame attack of level ε (cf. Definition 4) w.r.t. ∥ · ∥D in CN , which
we define to be a weighted Gabor-based norm:
∥w∥D =
√
w∗Dw. (7)
5
(a) Example CIFAR100 adversarial images, with
SSIM quality and ASR attack efficiency values.
Bold letters indicate the method with the best per-
formance in terms of both evaluation metrics.
(b) Spatial (top) and frequency (bottom) representation of
the proposed attack and the two baselines, corresponding to
the adversarial examples of Fig. 2a. Our attack adapts to the
SF patterns arising in the images, taking advantage of spec-
tral biases that persist across different ambient dimensions (cf.
Fig. 1b), thereby outperforming the baselines, which lack a
similar double localization.
Fig. 2: Evaluation of the baselines (ε = 16/255) and our attack (εDGF = ηε), on an exemplary RobustBench model [9].
D ∈ RN ×N is a diagonal weighting matrix that constitutes a function of the average coherence (5):
di =

τ + (N − 1)−1
⏐⏐⏐⏐⏐ N∑ j=1 ⟨ψi, ψj ⟩ ⏐⏐⏐⏐⏐   −1 , i = 1, . . . , N, τ > 0. (8)
Now, we rewrite (7) as ∥w∥D = ∥Ψδ∥D =
√
δT MD δ, where
MD = Ψ∗DΨ ∈ Cn×n. (9)
Why is (8) important? D should reflect frame geometry in a similar manner to the Grammian
operator (cf. Definition 1). By defining D as a regularized inverse proxy of the average coherence,
we perform downweighting – in a positive-definite and stable fashion due to the sufficiently small
τ > 0 – to prevent redundant frame elements from dominating the attack level, thereby enforcing a
perturbation norm that better reflects intrinsic signal-space complexity.
By Remark 2, Ψ allows for a lossless expansion, so we get δ = Ψ+w. Since w is an admissible frame
attack, by Lemma 5, δ is a spatial attack, and we can easily move our optimization problem to the
spatial domain; thus, (6) is equivalently written as
max
δ
L(x + δ, y) such that δT MD δ ≤ ε2. (10)
For MD as in (9), we introduce the perturbation set
CMD := {δ ∈ Rn | δT MD δ ≤ ε2}. (11)
To solve (10), we rely on projected gradient ascent, with direction dictated by CMD . Thus, we obtain
(Proof in Appendix B.2)
δk+1 = ΠCMD
(
δk + γ (ℜ(MD ))−1 ˜gk √
(˜gk)T (ℜ(MD ))−1 ˜gk
)
, (12)
where ˜gk = ∇δ L(x + δk), and ΠCMD (·) is the projection operator on CMD w.r.t. the ℓ2-norm, given below.
Proposition 6 (Proof in Appendix B.3). For Ψ ∈ FN ×n being the analysis operator associated to a
DGF and MD = Ψ∗DΨ, the projection operator on CMD defined in (11), w.r.t. the ℓ2-norm, is given
for any δ ∈ Rn as
ΠCMD (δ) = arg min δ′ ∈CMD ∥δ′ − δ∥2 =
{δ, δT MD δ ≤ ε2
(I + 2λℜ(MD ))−1δ, δT MD δ > ε2 , (13)
for a uniquely determined λ = λ(ε) > 0.
6
```

## 原文图表

![fig2-evaluation.png · PDF 第 6 页](assets/fig2-evaluation.png)
![page-06-image-01.png · PDF 第 6 页](assets/page-06-image-01.png)
![page-06-image-02.png · PDF 第 6 页](assets/page-06-image-02.png)

<!-- pdf-extraction:end -->
