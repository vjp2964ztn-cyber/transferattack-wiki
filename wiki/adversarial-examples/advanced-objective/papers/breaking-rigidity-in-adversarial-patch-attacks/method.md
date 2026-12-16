---
type: Advanced objective
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Breaking Rigidity in Adversarial Patch Attacks
section: method
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://eccv.ecva.net/virtual/2026/poster/5898
  title: Breaking Rigidity in Adversarial Patch Attacks
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
Breaking Rigidity in Adversarial Patch Attacks 5
Fig. 2: Overview of the proposed SmuDPatch generation framework. (i) Shape represen-
tation: the initial input anchor points form a series of circles. It generates new candidate
shapes by applying mutation and crossover to the parent population, producing a
child population with diverse, smooth, deformable shapes. The method performs inner
optimization to obtain the best deformable shape. (ii) Patch optimization: the best
shape adversarial patch applies to the training image through affine transformations
and updates the patch parameters using SGD to minimize the loss of an ensemble of
models, resulting in robust and transferable adversarial patches, SmuDPatch.
3 Proposed SmuDPatch Deformable Adversarial Patch
Generator
This section discusses the proposed method for creating diverse deformable shape
adversarial patches to benchmark various DNN image classifiers. The goal of
this method is to generate a universal adversarial patch for a chosen target class.
The patch is called universal because we apply the same optimized patch to
many different images. We begin by defining adversarial patch attacks on image
classification, and we perform the optimization in two stages. Unlike fixed shape
patches, this method first optimize a smooth deformable shape patch boundary
using an evolutionary search over a low-dimensional radial parameterization.
Second, once the evolutionary search selects the best shape, gradient descent
optimizes the patch texture. Thus, we optimize shape and texture sequentially,
not jointly. The findings of joint optimization of shape and texture are provided
in the appendix/supplementary.
3.1 Problem Definition
Given a clean image x with corresponding ground truth or label as y for an image
classification task, the adversarial patch attack aims to make the image classifier
f misclassify an adversarial image xadv .
xadv = (1 − µ) ⊙ x + µ ⊙ δ, (1)
6 V. Kumar et al.
where µ is the mask that is the tensor with the same size as the input image
x, whose components are ones where the patch should be applied and zeros
elsewhere [21]. δ is the adversarial patch that we compute. ⊙ represents the
element-wise Hadmard product. By introducing an adversarial patch, we aim to
manipulate the model’s output. The patch forces a misclassification for untargeted
attacks, ˆy ̸= y. The patch directs the model towards a target class yt for targeted
attacks, ensuring ˆy = yt. This study focuses on targeted attacks, considering
a patch effective if it successfully guides the model’s prediction to an intended
class.
3.2 Shape Representation
We first define a shape representation model to yield a universal adversarial
patch. Here are the details of initializing smooth deformable shapes for adversarial
patches.
1. Smooth and Deformable Patch (SmuDPatch): The closest work to ours
is by [51]. However, their Differential Evolution-based methods focus solely
on shape and typically optimizes the shape on a single visible and infrared
image pair. It result in a locally optimal patch shape that fails to generalize
across different objects or scenarios in the physical world [31]. Our method
represents the patch shape by a smooth closed contour constructed from a
set of radial variables. Unlike [7], who use a central point with corresponding
rays to form a polygon, we employ multiple anchor points distributed along
the patch contour. Moreover, instead of directly optimizing a dense binary
mask, we define the contour by N anchor points placed at uniformly spaced
angles around the patch center. In our implementation, N = 25.
Let the patch center be c = (ca, cb) and let
r = [r0, r1, . . . , rN −1] (2)
denote the vector of radial distances. For the i-th anchor point, the angular
position is fixed as
θi = 2πi N , i = 0, 1, . . . , N − 1, (3)
and the corresponding anchor point is
Pi =
[ca + ri cos θi
cb + ri sin θi
]
. (4)
Thus, the radial values r entirely control the degrees of freedom, while the
angular positions remain fixed. This produces a single closed star-convex-
like contour around the patch center. To obtain a smooth boundary, we
interpolate the anchor points using a centripetal Catmull–Rom spline. This
avoids the jagged boundaries that would arise from directly connecting the
Breaking Rigidity in Adversarial Patch Attacks 7
anchor points with straight line segments. We denote the resulting smooth
contour by µcon. We formulate the spline process as follows:
To generate a curve segment Ci between Pi and Pi+1, we use four an-
chor points: Pi−1, Pi, Pi+1, and Pi+2 with a centripetal Catmull-Rom spline
function CCRS(·) [48]. This spline function provides several advantages: it
prevents loops or self-intersections within a curve segment, avoids cusps, and
follows anchor points closely, which helps the curve to be smoother and natu-
ral. The formulation for Ci is as follows: Ci = CCRS(Pi−1, Pi, Pi+1, Pi+2).
When we combine n curve segments C0, C1, ...., CN −1, the patch contour µcon
can be expressed as:
µcon = ∪N −1 i=0 Ci,
with µcon closed, we define µ as follows:
µ(α) =
{
1, α inside µcon
0, α outside µcon
(5)
We can represent the patch’s shape by following Eq. (5). The material in the
appendix provides detailed formulas for this process.
2. Area-matched baseline: We control the patch size so that shape geometry,
not area, determines the attack performance. We normalize every candidate
shape to a fixed target area. Let A(µcon) denote the polygonal area enclosed
by the spline contour. We set the target area to
Atarget = 2500 pixels, (6)
which corresponds to ≈ 5% of a 224 × 224 image. We compute the scaling
factor
s =
√
Atarget
A(µcon) , (7)
and radially scale all contour points around the center so that the shape
matches the target area. This normalization allows a fair comparison between
different shapes under the same perturbation budget. We also generate
patches covering 8% and 10% of the image area (see appendix).
3. Evolutionary Shape Optimization: We optimize the patch shape by an
evolutionary algorithm operating on the radial vector r. This is necessary
because the shape-generation pipeline includes non-differentiable operations
such as spline sampling, polygon rasterization, integer rounding, and binary
thresholding. Consequently, we do not use standard backpropagation to
optimize the shape.
Each individual in the population represents a candidate radial vector:
r(k) = [r(k) 0 , r(k) 1 , . . . , r(k) N −1].
We generate the initial population by perturbing a roughly circular shape:
r(k) i ∼ max (5, r0 + ϵi) , ϵi ∼ U (−10, 10), (8)
8 V. Kumar et al.
with r0 = 40 in our implementation.
For each candidate shape, we generate a binary mask µ(r(k)), and we initialize
a temporary random patch texture within that mask. We then optimize this
temporary texture for a small number of gradient steps, while keeping the
shape fixed. We use the final targeted loss after this short inner optimization
to define the fitness of the candidate shape. Hence, the quality of a shape is
measured indirectly by how well it supports a quickly optimized adversarial
texture.
Let Lshape(r) denote the final inner-loop loss associated with shape r. We
define the fitness as
F (r) = 1 Lshape(r) + ε , (9)
where ε is a small positive constant for numerical stability.
At each generation, we rank the population by fitness, retain the top half as
parents, and generate the remaining individuals using one-point crossover and
Gaussian mutation. For two parent vectors r(c) and r(d), crossover produces
a child by concatenating a prefix from one parent and a suffix from the other.
Mutation then perturbs each radius as
r′ i = max (5, ri + ηi) , ηi ∼ N (0, σ2), (10)
where σ denotes the mutation strength. After a fixed number of generations,
we select the highest-fitness individual as the final shape. We set the popula-
tion size equal to 30 for each generation and use 20 total generations. We
have added more details in the appendix material
3.3 Optimization of Adversarial Patches
Once we find the best shape, we fix the corresponding binary mask. As adver-
sarial patches are designed for real-world use, they must remain effective under
unavoidable affine transformations, such as rotation, translation, and scaling.
Therefore, we include these transformations in the optimization process to ensure
effectiveness in physical-world settings. Consequently, we express the loss function
to be minimized as:
minδ EA∼T


F∑
f =1
I∑
i=1
L(xi ⊕ Aδ, yt; θf )

 (11)
Where δ is the adversarial patch that we compute, xi is one of image (I) samples
of the training data, θf is the parameter of the targeted model f , A is an affine
transformation randomly sampled from a set of affine transformation T , L is the
cross-entropy loss that quantifies the classification error between the target label
and the predicted one and ⊕ is a function that applies the patch on the input
image. Unlike the approach by [36], we use varying shapes, and by introducing
random affine transformations at each epoch, we diverge from [5]. We optimize
the objective function in Eq. 11 using gradient descent, iterating through all
Breaking Rigidity in Adversarial Patch Attacks 9
models in the ensemble, accumulating gradients, and updating the patch at the
end of each epoch. Fig. 2 summarizes our proposed framework to generate smooth
and deformable adversarial patches.
```

## 原文图表

![page-05-image-01.png · PDF 第 5 页](assets/page-05-image-01.png)

<!-- pdf-extraction:end -->
