---
type: Advanced objective
title: Appendix
description: Appendix 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Frame the adversary: a structure-aware attack methodology'
section: appendix
resource: paper.pdf#page=12
sources:
- id: pdf
  resource: paper.pdf#page=12
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2609.31128
  title: 'Frame the adversary: a structure-aware attack methodology'
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=12)

<!-- pdf-extraction:start -->

## 原文

```text
Appendices
A Details of Section 3
We present below the mathematical definition of a frame.
Definition 7 ([8]). A set (ψi)N i=1 of N vectors in Fn, N ≥ n, is a frame for Fn if and only if it is a
spanning set for Fn. Equivalently, if the inequalities
A∥x∥2 2 ≤
N∑
i=1
|⟨x, ψi⟩|2 ≤ B∥x∥2 2 (15)
hold for all x ∈ Fn, for some 0 < A ≤ B < ∞ (frame bounds), then (ψi)i∈N is a frame for Fn.
While frames are usually studied in the 1D case, e.g., for x ∈ Rn, they can be naturally extended to
2D data, by relying on tensor algebra of frames, since the tensor product of two frames is a frame
itself [31]. As a result, for x ∈ Rn×n and a DGF with associated analysis operator Ψ ∈ CN ×n as in
Definition 3, we have
(Ψ ⊗ Ψ)vec(x) = ΨxΨT = w ∈ CN ×N , (16)
with Ψ ⊗ Ψ being the analysis operator associated to a DGF in CN ×n ⊗ CN ×n ∼= CN 2 ×n2 . In this
case, we call Ψ a 2D separable DGF analysis operator. Similarly to Remark 2, 2D frames enable
lossless expansions [31]:
x = Ψ+w(Ψ+)T , (17)
12
Fig. 4: Examples of images and their adversarial counterparts, with SSIM quality and ASR attack efficiency values, evaluated
on a pretrained version of RegNet for ImageNet (top) and on a pretrained version of ResNet for CIFAR100 (bottom), for
ε = 8/255 and ε = 16/255, respectively, on the baselines, and εDGF = η8/255 εDGF = η16/255, respectively, on our
attack. Bold letters indicate the method with the best performance in terms of both evaluation metrics.
for Ψ+ ∈ Cn×N being the pseudo-inverse of Ψ ∈ CN ×n.
Based on the afore-described framework, we can readily extend the methodology we propose in
Section 4, to account for images x ∈ Rn×n, with adversarial attacks δ ∈ Rn×n, so w = ΨδΨT ∈
CN ×n is an admissible frame attack, due to Lemma 5; we give more details in Appendix B.4.
B Proofs of Section 4
B.1 Proof of Lemma 5
Proof. For the first bullet-point, let us assume that δ is a spatial attack of level ε in Fn, so that
∥δ∥Fn ≤ ε. Then, for w = Ψδ, we have
∥w∥FN = ∥Ψδ∥FN ≤ ∥Ψ∥opε.
By definition of Ψ, we conclude that w is an admissible frame attack of level ∥Ψ∥opε.
For the second bullet-point, let us suppose that w = Ψδ is an admissible frame attack of level
ε, so it holds ∥w∥FN ≤ ε. Then, due to the lossless expansion offered by the frame, we get
∥δ∥Fn = ∥Ψ+w∥Fn ≤ ∥Ψ+∥opε. The proof is complete.
B.2 Proof of derivation of (12)
Proof. We aim to solve (10) by a variant of projected gradient ascent. To that end, we seek the
steepest ascent direction under the geometry induced by the perturbation set (11). At iteration k, we
set ˜gk = ∇δ L(x + δk, y) and solve
u⋆ = arg max
u∈Rn
(˜gk)T u such that uT MD u ≤ 1. (18)
By definition of (8) and due to the injectivity of Ψ, MD is Hermitian and positive definite, and thus
invertible. Moreover, it holds uT MD u = uT ℜ(MD )u, for any u ∈ Rn.
We set the Langrangian of (18):
L(u; λ) = (˜gk)T u − λ(uT ℜ(MD )u − 1), λ ≥ 0. (19)
By the KKT conditions, we have
∇uL(u; λ) = 0 =⇒ ˜gk = 2λℜ(MD ) =⇒ u = (ℜ(MD ))−1 ˜gk 2λ . (20)
13
Table 2: Average ASR (in %) across source-target model pairs, computed from the off-diagonal entries of the heatmaps of
Fig. 5 and Fig. 6. Bold letters indicate better cross-model transferability.
ImageNet CIFAR100
Attack Pretrained RobustBench Pretrained RobustBench
Proposed (spatial-frequency-based) 75.4 63.5 96.9 83.8
AutoAttack (spatial-based) 44.0 41.6 89.6 64.9
F-PGD (frequency-based) 42.7 39.7 77.6 58.5
Imposing the active constraint uT ℜ(MD )u = 1 yields
(˜gk)T (ℜ(MD ))−1 ˜gk
(2λ)2 =⇒ 2λ =
√
(˜gk)T (ℜ(MD ))−1 ˜gk. (21)
Hence, the steepest ascent direction is given by
u⋆ = (ℜ(MD ))−1 ˜gk √
(˜gk)T (ℜ(MD ))−1 ˜gk . (22)
Then, deploying projected gradient ascent in the direction of (22) yields (12), which complements
the proof.
B.3 Proof of Proposition 6
Proof. Using standard optimization theory [7], we set a Langrangian
L(δ′; λ) = 1 2 ∥δ′ − δ∥2 2 + λ((δ′)T MD δ′ − ε2)
= 1 2 ∥δ′ − δ∥2 2 + λ((δ′)T ℜ(MD )δ′ − ε2), (23)
for λ ≥ 0. By KKT conditions, we get
∇δ′ L = 0 =⇒ (δ′ − δ) + 2λℜ(MD )δ′ = 0
=⇒ δ′ = (I + 2λℜ(MD ))−1δ, (24)
for (δ′)T ℜ(MD )δ′ ≤ ε2, λ((δ′)T ℜ(MD )δ′ − ε2) = 0. Since ℜ(MD ) is invertible, so is I +
2λℜ(MD ), for all λ ≥ 0.
If δ ∈ CMD , then it satisfies the constraint and λ = 0, yielding δ′ = δ. If δ /∈ CMD , then the constraint
is active, λ > 0 and δ′ = (I +2λℜ(MD ))−1δ, with λ chosen such that (δ′)T ℜ(MD )δ′ = ε2. Overall,
we have
ΠCMD (δ) =
{δ if δT MD δ ≤ ε2
(I + 2λℜ(MD ))−1δ if δT MD δ > ε2, (25)
which completes the first part of the proof.
Due to the positive definitiveness of MD (and ℜ(MD )), the set CMD is non-degenerate and the
projection is unique for all δ. To compute λ, we diagonalize ℜ(MD ), so that ℜ(MD ) = U ΛU T ,
where Λ is a diagonal matrix with entries µi > 0, i = 1, . . . , n, and set ζ = U T δ. We define
ϕ(λ) :=
n∑
i=1
µiζ 2 i
(1 + 2λµi)2 − ε2; (26)
it can be proven that ϕ is a strictly decreasing, continuous function. Moreover, ϕ(0) > 0 and
ϕ(λ)
λ→∞
−→ −ε2 < 0. (27)
By the intermediate value theorem and strict monotonicity, there is a unique λ∗ > 0 satisfying
ϕ(λ∗) = 0; we find λ∗ by solving ϕ(λ) = 0 using the bi-section method.
14
Fig. 5: ASR (in %) with ε = 8/255 and εDGF = η8/255, on ImageNet, for different pretrained (top) and RobustBench
(bottom) models. Left to right: proposed attack, AutoAttack, F-PGD. Color intensity indicates higher transferability.
We observe that our proposed attack is consistently more transferable than the baselines, as we double the attack level (cf.
Fig. 3a), across a variety of models. These results conform with our motivation deriving attacks from a principled methodology,
based on structured transforms.
B.4 Extension to a 2D setting
In Section 4, our proposed methodology considers 1D data; this is essential, in order to scale to 2D
data like the ImageNet and CIFAR100 coloured images, which we process batch- and channel-wise.
As such, we follow the 2D extension we describe in Appendix A. We capitalize all vectors to shift
to matrix notation, use a 2D separable DGF analysis operator, and perform separable, i.e., row-
and column-wise, weighting, using D (8). By turning to a Frobenius ∥ · ∥F -norm instead of the
ℓ2-norm for (7), we extend the latter in the 2D case as ∥Ψ∆ΨT ∥2 D = ∥W ∥2 D = tr(W T DW D),
or equivalently ∥W ∥D =
√
vec(W )T (D ⊗ D)vec(W ) = √ vec(∆)T (MD ⊗ MD )vec(∆), where
tr(·) denotes the trace of a matrix, and MD is as in (9). Then, by slightly abusing notation and
denoting the perturbation set for both 1D and 2D cases as CMD , we obtain for (11) and (12)
CMD = {∆ ∈ Rn×n : tr(∆T MD ∆MD ) ≤ ε2}, (28)
∆k+1 = ΠCMD
(
∆k + γ (ℜ(MD ))−1 ~Gk(ℜ(MD ))−1 √
( ~Gk)T (ℜ(MD ))−1 ~Gk(ℜ(MD ))−1
)
, (29)
respectively, where ~Gk = ∇∆L(X + ∆k, Y ), and in (29) we have used the identity (ℜ(MD ) ⊗
ℜ(MD ))−1 = (ℜ(MD ))−1 ⊗ (ℜ(MD ))−1. Then, the corresponding projection of Proposition 6 is
given by
ΠCMD (∆) = arg min ∆′ ∈CMD ∥∆′ − ∆∥F =
{∆, ∆ ∈ CMD
(I + 2λℜ(MD ))−1∆(I + 2λℜ(MD ))−1, ∆ /∈ CMD ,
(30)
which easily follows by mutatis mutandis adapting the proof presented in Appendix B.3, based on the
2D separability of all associated matrices.
15
Fig. 6: ASR (%) on CIFAR100, with ε = 16/255 for the baselines and εDGF = ηε for the proposed attack, on different
pretrained (top) and RobustBench (bottom) models. Color intensity indicates higher transferability. We notice that our
attack (left) is highly transferable, even more than on ImageNet (cf. Fig. 5), outperforming the baselines (middle and right),
for both pretrained and robust models.
C Additional experiments details & results
To construct the DGF, we need to use an adequate so-called window vector g (cf. Definition 3), on
which we perform the SF shifts. We select the Hann window vector g ∈ Rn, defined as
gj = 0.5
(
1 − cos
( 2jπ
n − 1
))
, (31)
j = 0, . . . , n − 1, commonly used for image-processing applications. The DGF parameters determine
the SF resolution of the representation, and the frame overcompleteness, ensuring αβ < n. Choosing
α = 1 enables maximal spatial sampling, allowing the representation to capture fine localized
structures, and β = 16 (for CIFAR100) and β = 112 (for ImageNet) provides a balanced frequency
resolution, that preserves relevant spectral information. This configuration yields a stable, overcom-
plete representation capable of capturing structured SF patterns, being central to our perturbation set
design. We also set τ = 10−6 for the constant ensuring the positive-definitiveness of the reweighting
matrix D defined in (8). We also calculate the scaling factor η separately for each dataset, as it is
dimension-dependent, due to the appearance of MD .
All experiments are implemented in PyTorch [21], with a batch size 8 for ImageNet and 32 for
CIFAR100, and conducted on two high-performance computing clusters, using NVIDIA A100 (40GB
VRAM) and H100 (80GB VRAM) GPUs. Under these configurations, the average execution time was
consistently under 20 minutes. An exception was the transferability analysis of AutoAttack, which
required exceedingly more computational time, which is natural, by definition of the AutoAttack’s
scheme. While AutoAttack has a predefined number of iterations for each of the attacks involved in
its design (e.g., it may be K = 100), we set the number of iterations to K = 20 for both our proposed
attack and the F-PGD, to enable a fair comparison. Relative to F-PGD, the additional cost of the
proposed attack arises from the implementation of ℜ(MD ), which requires applying its inverse on the
gradient of the loss and projecting onto the perturbation set at each iteration. All computations exploit
the separable structure of the transforms and are implemented via forward and adjoint operations.
The projection step reduces to applying (I + 2λℜ(MD ))−1 from the left and right via structured
linear solves. The scalar parameter λ is computed using a bisection procedure, which has logarithmic
16
cost and introduces only a negligible overhead compared to the cost of the transform operations. In
contrast, AutoAttack combines multiple iterative attacks and requires substantially more gradient
evaluations, leading to significantly higher runtime. In practice, the proposed attack incurs a moderate
overhead compared to F-PGD due to the additional structured solves, but remains considerably more
efficient than AutoAttack. Overall, it provides a favorable trade-off between computational cost and
attack performance. Upon acceptance, our code will become publicly available in a corresponding
Github repository, to support open science practices. For experimental completeness, we present
below complementary experiments to those of Section 5.2.
Similarly to Fig. 3a and Fig. 3b, we present transferability heatmaps, serving as comparisons between
the proposed attack and the baselines, on pretrained and RobustBench models. We illustrate the
results in Fig. 5 for ImageNet, with ε = 8/255 for the baselines and εDGF = ηε for our attack, and
in Fig. 6 for CIFAR100, with ε = 16/255 for the baselines and εDGF = ηε for our attack. To better
reflect transferability, we also present in Table 2, the average cross-model ASR, calculated according
to each heatmap of Fig. 5 and Fig. 6. We observe that, for the pretrained models, on both datasets,
our attack is almost identically effective to AutoAttack, in terms of self-model ASR, demonstrating
that attacks derived from an appropriate optimization problem, over a specified perturbation set,
can outperform frequency-based attacks that only follow the formulation of (3) and (4), without
being accompanied by a grounded maximization problem. Interestingly, while effectiveness and
transferability of both baselines increase as we transfer to a more noisy regime than that of Fig. 3a
and Fig. 3b, our attack still outperforms both baselines, consistently for both datasets, in terms of the
transferability rate. This further justifies our motivation for designing an optimization problem whose
perturbation constraint set is endowed with a DGF, which better aligns with inherent SF patterns of
natural images, thus the proposed attack captures more easily than purely spatial-/frequency-based
attacks the shared spectral sensitivities of a range of models, both pretrained and defended.
Finally, we illustrate original and adversarial image samples from ImageNet and CIFAR100, in
Fig. 4 top and bottom, respectively, pertaining to the proposed attack, AutoAttack, and F-PGD, on
pretrained models, as a means of examining whether our proposed methodology has the same effect
depicted in Fig. 1 and Fig. 2, which relied on RobustBench models evaluations. For these image
samples, we separately present in Fig. the attacks illustrated in the spatial and frequency domain, so
as to elaborate on the representation ability of each of the three attack methods. Firstly, we observe
that our attack outperforms the baselines, by scoring a mildly higher SSIM value, for both datasets,
albeit scoring the highest possible ASR, along with AutoAttack. Additionally, while all images retain
a reasonable visual quality, they exhibit structural differences in both spatial- and frequency-based
representations, highlighting that the attack effectiveness is not solely determined by operating in the
frequency domain, but rather by how perturbations are organized and constrained during optimization.
This phenomenon is further supported by Fig. 7, where we notice that the SF localization of the
proposed attack is more evident, spread strategically in the transformed-domain, than that of the
baselines. This observation conforms with our intuition of deploying Gabor frames, which induce
norms that align better with natural image patterns than standard-ℓp balls, thereby leading to an attack
that more flexibly handles image geometry to be highly effective, without sacrificing image quality.
D Impact Statement
This work advances the understanding of adversarial vulnerabilities in deep learning models, by
introducing a principled framework for generating frequency-based attacks, with our primary goal
being the improvement of robustness evaluation and creation of better defenses.
Specifically, our framework can help researchers and practitioners better understand fundamental
weaknesses in neural networks, particularly those that persist across different architectures. By
demonstrating that attacks constrained in structured transform domains can be highly effective –
even against adversarially trained models – we highlight the need for more comprehensive defense
mechanisms, accounting for highly structured frequency-based attacks. This could lead to more
robust models in safety-critical applications.
Like other adversarial attack research, this work could potentially be misused to compromise vision
systems. However, we believe the benefits of openly studying these vulnerabilities outweigh the risks,
as understanding attack mechanisms is essential for developing effective defenses. Our work does not
introduce fundamentally new attack capabilities, but rather provides a more principled understanding
17
(a) ImageNet
(b) CIFAR100
Fig. 7: Exemplary spatial (top) and frequency (bottom) representation of the proposed attack and the two baselines,
corresponding to the adversarial images of Figure 4. Similarly to Fig. 1b and Fig. 2b, we observe that the SF ability of our
attack, for both datasets, provides a balanced representation in the transformed space, while the baselines rely mostly on spatial
and frequency coordinates, thus missing the flexibility offered by the DGF.
of existing frequency-based attacks. By grounding adversarial behavior in a mathematically principled
framework, our study provides tools for interpreting model vulnerabilities in spectral terms. We
anticipate that these insights can encourage the development of robustness benchmarks and training
schemes that better account for structure in real-world data representations.
18
NeurIPS Paper Checklist
1. Claims
Question: Do the main claims made in the abstract and introduction accurately reflect the
paper’s contributions and scope?
Answer: [Yes].
Justification: All the claims found in the abstract and introduction are properly supported in
the main results of Sec. 4 and the experimental results of Sec. 5. Additionally, proofs for our
derived theory can be found in Appendix B and experimental extensions in Appendix C.
Guidelines:
• The answer [N/A] means that the abstract and introduction do not include the claims
made in the paper.
• The abstract and/or introduction should clearly state the claims made, including the
contributions made in the paper and important assumptions and limitations. A [No] or
[N/A] answer to this question will not be perceived well by the reviewers.
• The claims made should match theoretical and experimental results, and reflect how
much the results can be expected to generalize to other settings.
• It is fine to include aspirational goals as motivation as long as it is clear that these goals
are not attained by the paper.
2. Limitations
Question: Does the paper discuss the limitations of the work performed by the authors?
Answer: [Yes].
Justification: Throughout the paper, we state the limitations of our work, among which
the fact that a more thorough empirical evaluation is needed in the future for our proposed
methodology (cf. Sec. 5).
Guidelines:
• The answer [N/A] means that the paper has no limitation while the answer [No] means
that the paper has limitations, but those are not discussed in the paper.
• The authors are encouraged to create a separate “Limitations” section in their paper.
• The paper should point out any strong assumptions and how robust the results are to
violations of these assumptions (e.g., independence assumptions, noiseless settings,
model well-specification, asymptotic approximations only holding locally). The authors
should reflect on how these assumptions might be violated in practice and what the
implications would be.
• The authors should reflect on the scope of the claims made, e.g., if the approach was
only tested on a few datasets or with a few runs. In general, empirical results often
depend on implicit assumptions, which should be articulated.
• The authors should reflect on the factors that influence the performance of the approach.
For example, a facial recognition algorithm may perform poorly when image resolution
is low or images are taken in low lighting. Or a speech-to-text system might not be
used reliably to provide closed captions for online lectures because it fails to handle
technical jargon.
• The authors should discuss the computational efficiency of the proposed algorithms
and how they scale with dataset size.
• If applicable, the authors should discuss possible limitations of their approach to
address problems of privacy and fairness.
• While the authors might fear that complete honesty about limitations might be used by
reviewers as grounds for rejection, a worse outcome might be that reviewers discover
limitations that aren’t acknowledged in the paper. The authors should use their best
judgment and recognize that individual actions in favor of transparency play an impor-
tant role in developing norms that preserve the integrity of the community. Reviewers
will be specifically instructed to not penalize honesty concerning limitations.
3. Theory assumptions and proofs
19
Question: For each theoretical result, does the paper provide the full set of assumptions and
a complete (and correct) proof?
Answer: [Yes]
Justification: For the course of our theoretical results presented in Sec. 4, we state mini-
mal and justified assumptions, to clarify every possible dependency of the problem. All
associated proofs can be found in a complete form at Appendix B.
Guidelines:
• The answer [N/A] means that the paper does not include theoretical results.
• All the theorems, formulas, and proofs in the paper should be numbered and cross-
referenced.
• All assumptions should be clearly stated or referenced in the statement of any theorems.
• The proofs can either appear in the main paper or the supplemental material, but if
they appear in the supplemental material, the authors are encouraged to provide a short
proof sketch to provide intuition.
• Inversely, any informal proof provided in the core of the paper should be complemented
by formal proofs provided in appendix or supplemental material.
• Theorems and Lemmas that the proof relies upon should be properly referenced.
4. Experimental result reproducibility
Question: Does the paper fully disclose all the information needed to reproduce the main ex-
perimental results of the paper to the extent that it affects the main claims and/or conclusions
of the paper (regardless of whether the code and data are provided or not)?
Answer: [Yes]
Justification: In Sec. 5.1, we provide details on the experimental setup of the paper leading
to the corresponding experimental results. We also employ example datasets used in papers
that are close to our work, while in Sec. C, we outline more experimental details, including
choice of hyperparameters for reproducibility purposes.
Guidelines:
• The answer [N/A] means that the paper does not include experiments.
• If the paper includes experiments, a [No] answer to this question will not be perceived
well by the reviewers: Making the paper reproducible is important, regardless of
whether the code and data are provided or not.
• If the contribution is a dataset and/or model, the authors should describe the steps taken
to make their results reproducible or verifiable.
• Depending on the contribution, reproducibility can be accomplished in various ways.
For example, if the contribution is a novel architecture, describing the architecture fully
might suffice, or if the contribution is a specific model and empirical evaluation, it may
be necessary to either make it possible for others to replicate the model with the same
dataset, or provide access to the model. In general. releasing code and data is often
one good way to accomplish this, but reproducibility can also be provided via detailed
instructions for how to replicate the results, access to a hosted model (e.g., in the case
of a large language model), releasing of a model checkpoint, or other means that are
appropriate to the research performed.
• While NeurIPS does not require releasing code, the conference does require all submis-
sions to provide some reasonable avenue for reproducibility, which may depend on the
nature of the contribution. For example
(a) If the contribution is primarily a new algorithm, the paper should make it clear how
to reproduce that algorithm.
(b) If the contribution is primarily a new model architecture, the paper should describe
the architecture clearly and fully.
(c) If the contribution is a new model (e.g., a large language model), then there should
either be a way to access this model for reproducing the results or a way to reproduce
the model (e.g., with an open-source dataset or instructions for how to construct
the dataset).
20
(d) We recognize that reproducibility may be tricky in some cases, in which case
authors are welcome to describe the particular way they provide for reproducibility.
In the case of closed-source models, it may be that access to the model is limited in
some way (e.g., to registered users), but it should be possible for other researchers
to have some path to reproducing or verifying the results.
5. Open access to data and code
Question: Does the paper provide open access to the data and code, with sufficient instruc-
tions to faithfully reproduce the main experimental results, as described in supplemental
material?
Answer: [Yes]
Justification: Upon acceptance, we will provide a link to a public github repository with
pytorch code, and sufficient documentation for reproducibility of all the experimental results
that accompany the paper.
Guidelines:
• The answer [N/A] means that paper does not include experiments requiring code.
• Please see the NeurIPS code and data submission guidelines (https://neurips.cc/
public/guides/CodeSubmissionPolicy) for more details.
• While we encourage the release of code and data, we understand that this might not
be possible, so [No] is an acceptable answer. Papers cannot be rejected simply for not
including code, unless this is central to the contribution (e.g., for a new open-source
benchmark).
• The instructions should contain the exact command and environment needed to run to
reproduce the results. See the NeurIPS code and data submission guidelines (https:
//neurips.cc/public/guides/CodeSubmissionPolicy) for more details.
• The authors should provide instructions on data access and preparation, including how
to access the raw data, preprocessed data, intermediate data, and generated data, etc.
• The authors should provide scripts to reproduce all experimental results for the new
proposed method and baselines. If only a subset of experiments are reproducible, they
should state which ones are omitted from the script and why.
• At submission time, to preserve anonymity, the authors should release anonymized
versions (if applicable).
• Providing as much information as possible in supplemental material (appended to the
paper) is recommended, but including URLs to data and code is permitted.
6. Experimental setting/details
Question: Does the paper specify all the training and test details (e.g., data splits, hyperpa-
rameters, how they were chosen, type of optimizer) necessary to understand the results?
Answer: [Yes]
Justification: We briefly describe the main experimental setup in Section 5.1, and then
further elaborate on all details in Appendix C.
Guidelines:
• The answer [N/A] means that the paper does not include experiments.
• The experimental setting should be presented in the core of the paper to a level of detail
that is necessary to appreciate the results and make sense of them.
• The full details can be provided either with the code, in appendix, or as supplemental
material.
7. Experiment statistical significance
Question: Does the paper report error bars suitably and correctly defined or other appropriate
information about the statistical significance of the experiments?
Answer: [Yes].
Justification: All experiments are repeated at least 10 times with different random seeds,
and results are reported as averages over these runs. Additionally, we compute the standard
deviation across runs, which we found to be consistently small (typically below 0.05 in
21
absolute accuracy), and thus corresponding error bars are omitted from the figures for the
sake of readability.
Guidelines:
• The answer [N/A] means that the paper does not include experiments.
• The authors should answer [Yes] if the results are accompanied by error bars, confidence
intervals, or statistical significance tests, at least for the experiments that support the
main claims of the paper.
• The factors of variability that the error bars are capturing should be clearly stated (for
example, train/test split, initialization, random drawing of some parameter, or overall
run with given experimental conditions).
• The method for calculating the error bars should be explained (closed form formula,
call to a library function, bootstrap, etc.)
• The assumptions made should be given (e.g., Normally distributed errors).
• It should be clear whether the error bar is the standard deviation or the standard error
of the mean.
• It is OK to report 1-sigma error bars, but one should state it. The authors should
preferably report a 2-sigma error bar than state that they have a 96% CI, if the hypothesis
of Normality of errors is not verified.
• For asymmetric distributions, the authors should be careful not to show in tables or
figures symmetric error bars that would yield results that are out of range (e.g., negative
error rates).
• If error bars are reported in tables or plots, the authors should explain in the text how
they were calculated and reference the corresponding figures or tables in the text.
8. Experiments compute resources
Question: For each experiment, does the paper provide sufficient information on the com-
puter resources (type of compute workers, memory, time of execution) needed to reproduce
the experiments?
Answer: [Yes]
Justification: For the course of our experiments, we present detailed descriptions on the
computer resources in Appendix C.
Guidelines:
• The answer [N/A] means that the paper does not include experiments.
• The paper should indicate the type of compute workers CPU or GPU, internal cluster,
or cloud provider, including relevant memory and storage.
• The paper should provide the amount of compute required for each of the individual
experimental runs as well as estimate the total compute.
• The paper should disclose whether the full research project required more compute
than the experiments reported in the paper (e.g., preliminary or failed experiments that
didn’t make it into the paper).
9. Code of ethics
Question: Does the research conducted in the paper conform, in every respect, with the
NeurIPS Code of Ethics https://neurips.cc/public/EthicsGuidelines?
Answer: [Yes]
Justification: We preserved anonymity in our submission. Our submission abides by the
NeurIPS Code of Ethics.
Guidelines:
• The answer [N/A] means that the authors have not reviewed the NeurIPS Code of
Ethics.
• If the authors answer [No], they should explain the special circumstances that require a
deviation from the Code of Ethics.
• The authors should make sure to preserve anonymity (e.g., if there is a special consid-
eration due to laws or regulations in their jurisdiction).
22
10. Broader impacts
Question: Does the paper discuss both potential positive societal impacts and negative
societal impacts of the work performed?
Answer: [Yes]
Justification: We discuss potential societal impacts of our work in Appendix D.
Guidelines:
• The answer [N/A] means that there is no societal impact of the work performed.
• If the authors answer [N/A] or [No], they should explain why their work has no societal
impact or why the paper does not address societal impact.
• Examples of negative societal impacts include potential malicious or unintended uses
(e.g., disinformation, generating fake profiles, surveillance), fairness considerations
(e.g., deployment of technologies that could make decisions that unfairly impact specific
groups), privacy considerations, and security considerations.
• The conference expects that many papers will be foundational research and not tied
to particular applications, let alone deployments. However, if there is a direct path to
any negative applications, the authors should point it out. For example, it is legitimate
to point out that an improvement in the quality of generative models could be used to
generate Deepfakes for disinformation. On the other hand, it is not needed to point out
that a generic algorithm for optimizing neural networks could enable people to train
models that generate Deepfakes faster.
• The authors should consider possible harms that could arise when the technology is
being used as intended and functioning correctly, harms that could arise when the
technology is being used as intended but gives incorrect results, and harms following
from (intentional or unintentional) misuse of the technology.
• If there are negative societal impacts, the authors could also discuss possible mitigation
strategies (e.g., gated release of models, providing defenses in addition to attacks,
mechanisms for monitoring misuse, mechanisms to monitor how a system learns from
feedback over time, improving the efficiency and accessibility of ML).
11. Safeguards
Question: Does the paper describe safeguards that have been put in place for responsible
release of data or models that have a high risk for misuse (e.g., pre-trained language models,
image generators, or scraped datasets)?
Answer: [N/A]
Justification: : Our paper does not pose any such risks.
Guidelines:
• The answer [N/A] means that the paper poses no such risks.
• Released models that have a high risk for misuse or dual-use should be released with
necessary safeguards to allow for controlled use of the model, for example by requiring
that users adhere to usage guidelines or restrictions to access the model or implementing
safety filters.
• Datasets that have been scraped from the Internet could pose safety risks. The authors
should describe how they avoided releasing unsafe images.
• We recognize that providing effective safeguards is challenging, and many papers do
not require this, but we encourage authors to take this into account and make a best
faith effort.
12. Licenses for existing assets
Question: Are the creators or original owners of assets (e.g., code, data, models), used in
the paper, properly credited and are the license and terms of use explicitly mentioned and
properly respected?
Answer: [Yes]
Justification: All original owners of assets are properly credited, e.g., we cite the original
papers of the baseline attacks we investigate for comparison with our proposed attack.
23
Guidelines:
• The answer [N/A] means that the paper does not use existing assets.
• The authors should cite the original paper that produced the code package or dataset.
• The authors should state which version of the asset is used and, if possible, include a
URL.
• The name of the license (e.g., CC-BY 4.0) should be included for each asset.
• For scraped data from a particular source (e.g., website), the copyright and terms of
service of that source should be provided.
• If assets are released, the license, copyright information, and terms of use in the
package should be provided. For popular datasets, paperswithcode.com/datasets
has curated licenses for some datasets. Their licensing guide can help determine the
license of a dataset.
• For existing datasets that are re-packaged, both the original license and the license of
the derived asset (if it has changed) should be provided.
• If this information is not available online, the authors are encouraged to reach out to
the asset’s creators.
13. New assets
Question: Are new assets introduced in the paper well documented and is the documentation
provided alongside the assets?
Answer: [N/A]
Justification: We do not release new assets.
Guidelines:
• The answer [N/A] means that the paper does not release new assets.
• Researchers should communicate the details of the dataset/code/model as part of their
submissions via structured templates. This includes details about training, license,
limitations, etc.
• The paper should discuss whether and how consent was obtained from people whose
asset is used.
• At submission time, remember to anonymize your assets (if applicable). You can either
create an anonymized URL or include an anonymized zip file.
14. Crowdsourcing and research with human subjects
Question: For crowdsourcing experiments and research with human subjects, does the paper
include the full text of instructions given to participants and screenshots, if applicable, as
well as details about compensation (if any)?
Answer: [N/A]
Justification: No crowdsourcing or human subjects were involved in the experiments con-
ducted for this paper.
Guidelines:
• The answer [N/A] means that the paper does not involve crowdsourcing nor research
with human subjects.
• Including this information in the supplemental material is fine, but if the main contribu-
tion of the paper involves human subjects, then as much detail as possible should be
included in the main paper.
• According to the NeurIPS Code of Ethics, workers involved in data collection, curation,
or other labor should be paid at least the minimum wage in the country of the data
collector.
15. Institutional review board (IRB) approvals or equivalent for research with human
subjects
Question: Does the paper describe potential risks incurred by study participants, whether
such risks were disclosed to the subjects, and whether Institutional Review Board (IRB)
approvals (or an equivalent approval/review based on the requirements of your country or
institution) were obtained?
24
Answer: [N/A]
Justification: No IRB, crowd-sourcing, or research with human subjects were involved in
the experiments conducted for this paper.
Guidelines:
• The answer [N/A] means that the paper does not involve crowdsourcing nor research
with human subjects.
• Depending on the country in which research is conducted, IRB approval (or equivalent)
may be required for any human subjects research. If you obtained IRB approval, you
should clearly state this in the paper.
• We recognize that the procedures for this may vary significantly between institutions
and locations, and we expect authors to adhere to the NeurIPS Code of Ethics and the
guidelines for their institution.
• For initial submissions, do not include any information that would break anonymity (if
applicable), such as the institution conducting the review.
16. Declaration of LLM usage
Question: Does the paper describe the usage of LLMs if it is an important, original, or
non-standard component of the core methods in this research? Note that if the LLM is used
only for writing, editing, or formatting purposes and does not impact the core methodology,
scientific rigor, or originality of the research, declaration is not required.
Answer: [N/A]
Justification: The core methods developed during the present research do not involve LLMs
as any important, original, or non-standard components.
Guidelines:
• The answer [N/A] means that the core method development in this research does not
involve LLMs as any important, original, or non-standard components.
• Please refer to our LLM policy in the NeurIPS handbook for what should or should not
be described.
25
```

## 原文图表

![fig4-examples.png · PDF 第 13 页](assets/fig4-examples.png)
![fig5-heatmaps.png · PDF 第 15 页](assets/fig5-heatmaps.png)
![fig6-heatmaps.png · PDF 第 16 页](assets/fig6-heatmaps.png)
![fig7-spectral.png · PDF 第 18 页](assets/fig7-spectral.png)
![page-13-image-01.png · PDF 第 13 页](assets/page-13-image-01.png)
![page-13-image-02.png · PDF 第 13 页](assets/page-13-image-02.png)
![page-15-image-01.png · PDF 第 15 页](assets/page-15-image-01.png)
![page-16-image-01.png · PDF 第 16 页](assets/page-16-image-01.png)
![page-18-image-01.png · PDF 第 18 页](assets/page-18-image-01.png)
![page-18-image-02.png · PDF 第 18 页](assets/page-18-image-02.png)

<!-- pdf-extraction:end -->
