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
  at: '2026-12-05T10:48:33+00:00'
paper_title: Perspective-Invariant Attack with Enhanced Transferability of Adversarial Examples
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
III. METHODOLOGY
A. Threat Model and Problem Formulation
Threat Model. We adopt the standard digital, transfer-
based, black-box setting used in prior input-transformation
attacks [11], [19]: the attacker has white-box access only to a
surrogate model 𝐹 (a pre-trained image classifier) but has no
knowledge of the target models, including their architectures,
parameters, and training data. Adversarial examples 𝑥adv are
crafted on 𝐹 under an ℓ∞ perturbation budget and applied
in the digital image domain. The adversary’s goal is to
cause the unknown target models to misclassify 𝑥adv. The
viewpoint analogy serves only as geometric motivation, and
our perspective transformation is applied purely as a digital
input transformation.
Problem Formulation. Given a benign image 𝑥, a surrogate
model 𝐹, and a ground-truth label 𝑦, the optimization objective
on the surrogate model in an untargeted setting can be
formulated as:
arg min
𝑥adv
ℒ(𝐹(𝑥adv),𝑦), 𝑠.𝑡. ∥𝑥−𝑥adv∥∞≤ 𝜖, (1)
where ℒ is the adversarial loss (e.g., negative cross-entropy
loss) and 𝜖 is the perturbation budget.
To solve the problem above, existing methods usually adopt
the iterative gradient-based technique, e.g., the MI-FGSM [12],
formulated as follows:
𝑔𝑖+1 =∇𝑥ℒ(𝐹(𝑥adv 𝑖 ),𝑦), (2)
˜𝑔𝑖+1 = 𝜇·˜𝑔𝑖 +𝑔𝑖+1/∥𝑔𝑖+1∥1, (3)
𝑥adv 𝑖+1 =𝑥adv 𝑖 −𝜂· sign (˜𝑔𝑖+1 ) , (4)
𝑥adv 𝑖+1 = Clip𝑥,𝜖 ( 𝑥adv 𝑖+1 ) , (5)
where 𝑔𝑖 is the gradient of the loss function with respect to
the input image 𝑥 in the 𝑖-th iteration. 𝜇 is the momentum
decay factor, and 𝜂 is the step size. 𝑥adv 𝑖+1 is clipped within the
𝜖 bound. Initially, we set 𝑥adv 0 =𝑥 and ˜𝑔0 = 0.
B. Motivation
Input transformation-based attacks improve adversarial trans-
ferability by making input images more diverse. However,
existing methods mainly use fixed geometric operations with
limited degrees of freedom (DOF). For example, methods like
resizing, translation, or block-wise shuffling explore only a
very small transformation space. They fail to capture the global
perspective transformations induced by viewpoint changes.
As a result, the generated adversarial examples often overfit
to this narrow space, limiting their ability to transfer to
black-box models. Changes in camera position or object
angles create a natural hierarchy of geometric transformations.
This hierarchy ranges from simple 2-DOF translation up to
complex 8-DOF projective transformations. It is important
to note that lower-DOF operations like translation and affine
transformations are mathematically special cases of the broader
perspective transformation family. Unlike manually designed
image distortions, these perspective transformations greatly
increase image diversity while preserving straight lines and the
object’s geometric structure. This observation motivates us to
fully utilize the high-DOF perspective transformation family
for generating adversarial examples. By exploring the entire
hierarchy of perspective changes, ranging from simple low-DOF
cases to the full 8-DOF projective mapping, we can overcome
the geometric limitations of previous attacks. As illustrated in
Figure 3, as the degrees of freedom increase (e.g., from 2 to
8 DOF), the transformed images become progressively more
diverse, leading to stronger adversarial transferability.
A natural question arises: should we use transformations with
even higher degrees of freedom, such as non-rigid operations
like thin plate splines (TPS) or elastic deformations? We
4
(a)
 (b)
Fig. 3: (a) Vertex sampling, where 𝛿𝑚𝑎𝑥 is the distortion budget.
Each corner is sampled within the sampling box around its
original vertex and may fall outside the image; out-of-frame
regions are then cropped to the original size. (b) Attack success
rates (%) under different DOF (ResNet-50 and ConViT as
surrogate and target). As the geometric DOF increases from 2
to 8, adversarial transferability consistently improves.
conjecture that while global parametric transformations provide
stable gradient directions by preserving geometric structures,
the unconstrained warping introduced by non-rigid operations
might disrupt these directions, leading to suboptimal adversarial
transferability. To validate this, we conduct a systematic
comparison in Section V-D. As shown in Table I below, the
experimental results suggest that increasing geometric flexibility
beyond projective transformations does not necessarily improve
attack performance, highlighting the effectiveness of the 8-DOF
perspective transformation as a well-balanced choice.
Method Transformation Type ASR (%)
Baseline (MI-FGSM) None 13.7
Affine Global (6-DOF) 41.3
Elastic Non-rigid (High) 23.0
TPS Non-rigid (High) 37.5
Perspective (Ours) Global (8-DOF) 49.3 (Highest)
TABLE I: Attack success rates (%) under different transforma-
tion types, using ResNet-50 and ConViT as the surrogate and
target models, respectively. While non-rigid transformations
(e.g., Elastic and TPS) introduce higher flexibility, they do
not yield better transferability than global parametric transfor-
mations. Our 8-DOF perspective transformation achieves the
highest success rate.
C. Proposed Method
In this section, we first introduce perspective transformation
and then present our perspective-invariant attack (PIA) and PIA-
Mix. Figure 4 provides an overview of our approach: the upper
part illustrates the overall attack pipeline, where transformations
are sampled from a Complementary Transformation Pool to
generate diverse inputs for gradient computation; the lower part
details our core perspective transformation, including the Multi-
DOF vertex sampling strategy and the procedure for solving the
transformation matrix. In contrast to existing transformation-
based attacks that typically apply a single geometric operation
with limited DOF (e.g., resizing or translation), our method
introduces two key designs: (1) Multi-DOF Vertex Sampling,
which systematically explores the full hierarchy of perspective
transformations from 2 to 8 DOF, covering a significantly
richer geometric space; and (2) the Complementary Transfor-
mation Pool, which unifies our perspective transformation with
auxiliary methods to exploit their complementary strengths
without additional computational overhead. In the following,
we present each component from the ground up, starting with
the perspective transformation itself and building toward the
complete PIA and PIA-Mix frameworks.
1) Perspective Transformation: This transformation, also
known as the projective transformation, can be represented as
a 3× 3 matrix[ℎ𝑖𝑗]3×3 [49]:
 ˆ𝑢 ˆ𝑣 ˆ𝑤  =  ℎ11 ℎ12 ℎ13 ℎ21 ℎ22 ℎ23 ℎ31 ℎ32 1   𝑢 𝑣 1  , (6)
𝑢′= ˆ𝑢 ˆ𝑤 = ℎ11𝑢+ℎ12𝑣+ℎ13 ℎ31𝑢+ℎ32𝑣+ 1 ,
𝑣′= ˆ𝑣 ˆ𝑤 = ℎ21𝑢+ℎ22𝑣+ℎ23 ℎ31𝑢+ℎ32𝑣+ 1 , (7)
where (𝑢,𝑣) are the coordinates of the original image, (𝑢′,𝑣′)
are the coordinates of the transformed image, and ℎ𝑖𝑗 are the
elements of the transformation matrix. To address the issues
of holes and pixel overlapping in the transformed image, we
can employ inverse mapping to establish a correspondence
between the transformed and original images. Specifically,
for each pixel coordinate (𝑢′,𝑣′) in the transformed image,
we compute its corresponding position (𝑢,𝑣) in the original
image by applying the inverse transformation matrix. Since the
computed coordinates (𝑢,𝑣) may not be integer coordinates, we
can utilize interpolation techniques (e.g., bilinear interpolation)
to estimate the pixel value at(𝑢,𝑣).
The commonly used transformations such as scaling, rotation,
and translation can be represented as special cases of the
projective transformation. For example,
[
ℎ11 ℎ12
ℎ21 ℎ22
]
defines
scaling and rotation, while parameters ℎ13 and ℎ23 represent
translation. Existing transformation-based attacks have proved
that scaling [11], translation [34], and rotation [20] are effective
for enhancing the transferability of adversarial examples.
However, the perspective transformation still remains under-
explored in the context of adversarial attacks. Specifically,
the parameters ℎ31 and ℎ32 control the perspective of the
transformed image, which is not considered in existing input
transformation-based attacks.
2) Randomized Four-Corner Parameterization: Based on
Equation 6, the degree of freedom (DOF) of the perspective
transformation is eight. Thus, given four pairs of corresponding
points in a 2D image, we can solve for the transformation
matrix. Specifically, we randomly sample four positions in the
input image and use them as the four corners of the transformed
image. We formulate the four randomized corner positions as
follows:
𝑢′ 𝑖,𝑗 =𝑢𝑖,𝑗 + int
(
𝜉ℎ 𝑖,𝑗 ·(𝛿𝑚𝑎𝑥 · ℎ 2 )
)
,
𝑣′ 𝑖,𝑗 =𝑣𝑖,𝑗 + int ( 𝜉𝑤 𝑖,𝑗 ·(𝛿𝑚𝑎𝑥 · 𝑤 2 ) ) ,
where 𝑖∈{0,ℎ− 1},𝑗∈{0,𝑤− 1},
(8)
5
Complementary
Transformation Pool
Auxiliary Methods
(Optional Module)
Our Perspective
(Core Module in PIA)
N Copies
Surrogate
Model
Adversarial
Loss
Input
Average Gradient
Our Perspective Transformation
The Pipeline of Our Method
Multi-DOF Vertex Sampling
Independent Corners
Derived Corners
Sample
Categorical Distribution
Mode 4
Projective
Mode 3
Affine
Mode 2
Similarity
Mode 1
Translation
4 independently
sampled corners
3 independently
sampled corners
2 independently
sampled corners
1 independently
sampled corners
6 DOF8 DOF 4 DOF 2 DOF
Solve for the Parameters
Inverse
Mapping
Bilinear
Interpolation
Distortion Budget
p PIA: Only
p PIA-Mix:          & Auxiliary
Fig. 4: Overview of the proposed method. Upper: The pipeline of PIA-Mix. Transformations are sampled from a Complementary
Transformation Pool 𝒫 containing our Φ(·) and auxiliary methods. Gradients over 𝑁 transformed copies are averaged for
momentum-based updates. When 𝒫 contains only Φ(·), it reduces to PIA. Lower: Our Perspective Transformation Φ(·). The
left panel shows Multi-DOF Vertex Sampling: from Mode 4 to Mode 1, the number of independently sampled corners decreases
from 4 to 1, yielding 8 to 2 DOF. The right panel derives the 3× 3 transformation matrix[ℎ𝑖𝑗] from the sampled corners.
where 𝜉ℎ 𝑖,𝑗 and 𝜉𝑤 𝑖,𝑗 are randomly sampled from the uniform
distribution 𝑈(−1, 1); ℎ and 𝑤 are the height and width of
the input image, respectively; 𝛿𝑚𝑎𝑥 is the maximum distortion
budget; 𝛿𝑚𝑎𝑥 · ℎ 2 and 𝛿𝑚𝑎𝑥 · 𝑤 2 are the maximum displacements
of the corner positions; (𝑢𝑖,𝑗,𝑣𝑖,𝑗) represents a corner position
of the input image; 𝑢′ 𝑖,𝑗 and 𝑣′ 𝑖,𝑗 are the coordinates of the
transformed corner position. Note that the transformed corner
coordinates (𝑢′ 𝑖,𝑗,𝑣′ 𝑖,𝑗) are allowed to fall outside the original
image boundaries. The resulting transformed image is then
simply cropped to maintain the original spatial dimensions.
3) Multi-DOF Vertex Sampling: In the above formulation,
Equation 8 samples four corner positions independently. How-
ever, this pure 4-point sampling is strongly biased toward
the generic projective space, leaving lower-degree-of-freedom
(DOF) transformations (e.g., affine or pure translation) heavily
under-represented. In fact, four independently sampled corners
form a parallelogram (i.e., yield an affine map with ℎ31=ℎ32=0)
only with vanishingly small probability:
Lemma 1: Let four points be sampled independently, with
the 𝑘-th point drawn uniformly from an 𝑁𝑥×𝑁𝑦 grid of integer
positions centered at the 𝑘-th vertex of a parallelogram. Then
the probability that the four points form a parallelogram is
𝑃aff(𝑁𝑥,𝑁𝑦)= 2𝑁2 𝑥 + 1 3𝑁3 𝑥 · 2𝑁2 𝑦 + 1 3𝑁3 𝑦 . (9)
Proof. Label the corners cyclically, so {𝑃1,𝑃3} and {𝑃2,𝑃4} are
the two pairs of opposite vertices; a quadrilateral is a parallel-
ogram iff its diagonals share a midpoint, i.e., 𝑃1+𝑃3 =𝑃2+𝑃4.
As the box centers already form a parallelogram, this reduces
to 𝑎1+𝑎3 = 𝑎2+𝑎4 for the 𝑥-offsets 𝑎𝑘 (and independently
for the 𝑦-offsets). On one axis, 𝑎1+𝑎3 and 𝑎2+𝑎4 are i.i.d.
sums of two uniform offsets and hence follow the triangular
pmf 𝑝𝑘 =(𝑁−|𝑘|)/𝑁2, so they coincide with probability˝
𝑘 𝑝2 𝑘 = 1 𝑁4 ˝ |𝑘|<𝑁(𝑁−|𝑘|)2 = 2𝑁2+1 3𝑁3 . Multiplying the independent 𝑥- and 𝑦-axes yields Equation 9. □
Corollary 1: Under Equation 8 with budget 𝛿𝑚𝑎𝑥, each corner
is sampled from a box of 𝑁𝑥 ≈ 𝛿𝑚𝑎𝑥𝑤 by 𝑁𝑦 ≈ 𝛿𝑚𝑎𝑥ℎ integer
positions, so 𝑃aff ≈ 4/(9𝑤ℎ𝛿2 𝑚𝑎𝑥). For our setting (𝛿𝑚𝑎𝑥=0.6,
𝑤=ℎ=299), 𝑃aff ≈ 1.4× 10−5.
Hence pure 4-point sampling almost surely yields a genuine
8-DOF transformation and rarely covers lower-DOF cases. To
improve the coverage across the perspective transformation
hierarchy, we introduce a multi-DOF vertex sampling strategy.
Specifically, we define four transformation modes, where
Mode 𝑘 (𝑘∈{4, 3, 2, 1}) randomly samples 𝑘 independent
vertices and deterministically infers the remaining 4−𝑘 corners
to enforce the corresponding geometric constraint. We first draw
a mode from the categorical distribution π=(𝜋4,𝜋3,𝜋2,𝜋1),
where 𝜋𝑘 denotes the probability of selecting Mode 𝑘. Con-
cretely, Mode 4 (8-DOF) samples all four corners independently,
yielding a general 8-DOF projective transformation. Mode 3
(6-DOF) samples three corners independently and computes the
fourth as the vertex that completes a parallelogram. Mode 2 (4-
DOF) samples two diagonally opposite corners and constructs
the other two to form a rectangle. Mode 1 (2-DOF) samples a
single displacement vector and applies it uniformly to all four
corners, reducing to a 2-DOF translation.
Regardless of the sampled mode, the process ultimately
yields four corner endpoints, which allows us to formulate the
6
unified perspective transformation function Φ(·) as:
Φ(𝑥;[ℎ𝑖𝑗])=Φ(𝑥;𝛿𝑚𝑎𝑥,𝜋), (10)
where [ℎ𝑖𝑗] is the derived perspective transformation matrix.
Given an image 𝑥, once the four corners are determined by the
distortion budget 𝛿𝑚𝑎𝑥 and the mode distribution 𝜋, we can
obtain eight equations based on Equation 7. By solving these
equations, we compute the final transformation matrix[ℎ𝑖𝑗].
4) Perspective-Invariant Attack (PIA): Building upon the
multi-DOF perspective transformation function Φ(·), we pro-
pose our Perspective-Invariant Attack (PIA). The core idea is
straightforward: by forcing the adversarial examples to remain
misclassified across a wide range of geometric distortions, we
prevent the perturbations from overfitting to the source model’s
specific feature alignments, thereby significantly improving
cross-model transferability.
Specifically, we integrate Φ(·) seamlessly into the stan-
dard momentum iterative framework (MI-FGSM). In each
optimization step, we generate 𝑁 transformed copies of the
current adversarial image 𝑥adv 𝑖 using our randomized Φ(·). The
gradients are then calculated and averaged over these geometric
variants. Formally, Equation 2 is reformulated as follows:
𝑔𝑖+1 = 1 𝑁
𝑁Õ
𝑗=1
∇𝑥ℒ(𝐹(Φ(𝑥adv 𝑖 ;𝛿𝑚𝑎𝑥,𝜋)𝑗),𝑦), (11)
where Φ(·)𝑗 denotes the 𝑗-th randomly sampled perspective
transformation instance. By solely replacing conventional aug-
mentation techniques with our multi-DOF Φ(·), PIA establishes
a new state-of-the-art in transferability.
5) PIA with Complementary Transformation Pool (PIA-
Mix): While our proposed Perspective-Invariant Attack (PIA)
generates highly transferable adversarial examples indepen-
dently, its core mechanism explores the global geometric space.
This mechanism is inherently orthogonal to existing input
transformations that focus on multi-scale spatial augmentations
with local fusion (e.g., SID) or block-level spatial disruptions
(e.g., SIA, BSR).
To seamlessly exploit the combinations of different transfor-
mations without introducing significant computational overhead,
we propose a generic extension termed PIA-Mix, which
maintains a Complementary Transformation Pool 𝒫. Rather
than simply stacking augmentations, we treat 𝒫 as a con-
figurable distribution of distinct transformations. During the
𝑁-sample gradient averaging in each attack iteration, we
sample transformations such that our perspective transformation
Φ(·) acts as the primary driver (e.g., selected with a 50%
probability), while the remaining slots are filled by randomly
sampling from auxiliary methods in the pool. By keeping the
total number of transformations 𝑁 strictly constant, PIA-Mix
further improves adversarial transferability gains with minimal
additional overhead.
Formally, we incorporate this pool-based strategy into the
MI-FGSM framework, updating Equation 11 as follows:
𝑔𝑖+1 = 1 𝑁
𝑁Õ
𝑗=1
∇𝑥ℒ(𝐹(𝜙𝑗(𝑥adv 𝑖 )),𝑦), where 𝜙𝑗 ∼𝒫, (12)
Algorithm 1 PIA-Mix Algorithm
Input: Surrogate model 𝐹, clean image 𝑥, true label 𝑦,
iteration number 𝑇, perturbation budget 𝜖, step size 𝜂,
decay factor 𝜇, height ℎ, width 𝑤, number of transformed
copies 𝑁
Input: Maximum distortion budget 𝛿𝑚𝑎𝑥 and vertex mode
distribution 𝜋 for our Φ(·)
Input: Transformation pool 𝒫 and their sampling probabilities
Output: An adversarial example 𝑥adv
1: 𝑥adv 0 =𝑥, ˜𝑔0 = 0.
2: for 𝑖= 0 to 𝑇− 1 do
3: 𝑔𝑖+1 = 0 ⊲ Gradients of 𝑁 transformed images
4: for 𝑗= 0 to 𝑁− 1 do
5: Randomly select a function 𝜙𝑗(·) from𝒫
6: if 𝜙𝑗(·) is our Φ(·) then ⊲ Get matrix[ℎ𝑖𝑗]
7: Sample corner positions with 𝛿𝑚𝑎𝑥 and 𝜋
8: For each corner pair (𝑢,𝑣) and (𝑢′,𝑣′), obtain:
𝑢′= ℎ11𝑢+ℎ12𝑣+ℎ13
ℎ31𝑢+ℎ32𝑣+ 1 ,
𝑣′= ℎ21𝑢+ℎ22𝑣+ℎ23
ℎ31𝑢+ℎ32𝑣+ 1 ,
9: Collect eight equations and solve for[ℎ𝑖𝑗]
10: end if
11: 𝑔𝑖+1 = 𝑔𝑖+1 +∇𝑥ℒ(𝐹(𝜙𝑗(𝑥adv 𝑖 )),𝑦)
12: end for
13: Calculate ˜𝑔𝑖+1 = 𝜇·˜𝑔𝑖 +𝑔𝑖+1/∥𝑔𝑖+1∥1 ⊲ Momentum
14: Update example 𝑥adv 𝑖+1 =𝑥adv 𝑖 −𝜂· sign(˜𝑔𝑖+1)
15: Clip 𝑥adv 𝑖+1 to be ℓ∞-bounded by 𝜖
16: end for
17: 𝑥adv =𝑥adv 𝑇
18: return 𝑥adv
where 𝒫 defines the sampling space comprising our Φ(·) and
other candidate methods. We sample 𝜙𝑗 from 𝒫 according to
a predefined probability distribution.
This generic formulation not only verifies that PIA funda-
mentally expands the attack surface beyond existing techniques,
but also provides a flexible framework for future combinations.
We provide detailed isolated studies and optimal combination
analyses in our ablation experiments.
6) PIA Algorithm: We summarize the PIA-Mix algorithm
in Algorithm 1, and PIA can be seen as a special case of
PIA-Mix when 𝒫 only contains our perspective transformation
Φ(·). In each iteration of PIA-Mix, we randomly transform the
input using a set of transformation functions 𝒫, including our
perspective transformation Φ(·), which has been overlooked
in existing attack methods. We sum the gradients of the
transformed images to obtain the final gradient 𝑔′. Since
𝑔′ will be normalized when calculating the momentum 𝑔𝑖+1,
we can omit the averaging operation. Finally, we update the
intermediate adversarial example 𝑥adv 𝑖 using the sign of the
momentum, and clip it to be ℓ∞-bounded by 𝜖.
```

## 原文图表

![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](assets/page-04-image-02.png)
![page-05-image-01.png · PDF 第 5 页](assets/page-05-image-01.png)
![page-05-image-02.png · PDF 第 5 页](assets/page-05-image-02.png)
![page-05-image-03.png · PDF 第 5 页](assets/page-05-image-03.png)
![page-05-image-04.png · PDF 第 5 页](assets/page-05-image-04.png)
![page-05-image-05.png · PDF 第 5 页](assets/page-05-image-05.png)
![page-05-image-06.png · PDF 第 5 页](assets/page-05-image-06.png)
![page-05-image-07.png · PDF 第 5 页](assets/page-05-image-07.png)
![page-05-image-08.png · PDF 第 5 页](assets/page-05-image-08.png)
![page-05-image-09.png · PDF 第 5 页](assets/page-05-image-09.png)
![page-05-image-10.png · PDF 第 5 页](assets/page-05-image-10.png)
![page-05-image-11.png · PDF 第 5 页](assets/page-05-image-11.png)
![page-05-image-12.png · PDF 第 5 页](assets/page-05-image-12.png)
![page-05-image-13.png · PDF 第 5 页](assets/page-05-image-13.png)
![page-05-image-14.png · PDF 第 5 页](assets/page-05-image-14.png)
![page-05-image-15.png · PDF 第 5 页](assets/page-05-image-15.png)

<!-- pdf-extraction:end -->
