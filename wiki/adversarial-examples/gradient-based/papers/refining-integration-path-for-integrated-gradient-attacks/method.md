---
type: Gradient-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-18T10:34:35+00:00'
paper_title: Improving Integrated Gradient-based Transferable Adversarial Examples by Refining the Integration
  Path
section: method
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2412.18844v1
  title: Improving Integrated Gradient-based Transferable Adversarial Examples by Refining the Integration
    Path
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
Methodology
Integrated Gradients in Transferable Attacks
Given a clean image x with channel C, height H, width W ,
true label y, transferable attacks optimize an adversarial per-
turbation δ′ bounded by ϵ on a surrogate model f . This pro-
cess can be formulated as:
δ′ = arg max
δ
L(f (x + δ), y), s.t. ∥δ∥∞ ≤ ϵ, (1)
where f (x) denotes the softmax output, and L is the loss
function, typically the cross-entropy loss. ϵ is commonly
an Lp norm and also other percetual measures are ex-
plored (Zhao, Liu, and Larson 2020, 2023; Chen et al. 2024).
Integrated gradients (IG) is a tensor with the same dimen-
sion as the input image. Given a surrogate model f , the i-th
element of IG during generating the adversarial perturbation
can be obtained by:
IG(xt)i = ((xt)i − bi) ·
∫ 1
0
∂f (b + α · (xt − b))
∂(xt)i
dα, (2)
where xt = x + δt is the input image at the t-th iteration,
the baseline b is typically a black image, and ((xt) − b) is a
straight integration path. Eq. (2) can be approximated by:
IG(xt)i ≈ ((xt)i − bi) NI ·
NI −1∑
k=0
∂f (b + k+λ NI · (xt − b))
∂(xt)i
,
(3)
where NI is the number of interpolation points, and the po-
sition factor λ ∈ [0, 1] is introduced to control the position
of interpolated points in each segment of the straight path.
In the following, we present our transferable attack
method that refines the existing IG-based method by gradu-
ally achieving multiple, monotonic, and diversified integra-
tion paths, as illustrated in Figure 2.
(c) MuMoIG (d)  MuMoDIGall (e) MuMoDIG
1
NB
3
2
……
Input Image Transformed Input ImageBaseline Image Monotonical Integration Path Non-Monotonic Integration Path
(b) MuIG
1
NB
3
2
……
Pixel Value Increase
Pixel Value Increase
0
(a) MIG
…… ……
Figure 2: (a) MIG (Ma et al. 2023) adopts a single integration path with a black image baseline. Our (b) MuIG adopts multiple
integration paths with arbitrary baselines, with (c) MuMoIG further enforcing monotonicity, (d) MuMoDIGall diversifying paths
and keeping all without enforcing their monotonicity, and (e) MuMoDIG removing non-monotonic diversified paths.
Prediction
Baseline Input
High Curvature
Position
Figure 3: The influence of the output manifold’s high curva-
ture position towards the single integration path.
Attack with Multiple Monotonic Integration Paths
Existing work on model interpretability demonstrates that
IG with only one integration path may accumulate unstable
gradients due to the high curvature position of the output
manifold (Kapishnikov et al. 2021), as illustrated in Figure
3. We suppose this problem would also limit the direct use of
IG in transferable attacks. Therefore, we propose the Multi-
ple Integrated Gradients (MuIG), assuming that the baseline
b follows a certain distribution rather than a fixed black im-
age as before (Huang and Kong 2022; Ma et al. 2023). To
this end, the i-th element of MuIG becomes:
M uIG(xt)i = Eb(IG(xt)i), (4)
which adds the expectation operation Eb to Eq. 2.
When utilizing multiple integration paths to interpret
DNNs, there are numerous options for baseline selection
(Sturmfels, Lundberg, and Lee 2020), such as solid color im-
ages, noisy images, and blurred images (Xu, Venugopalan,
and Sundararajan 2020). However, our exploratory exper-
iments show that using arbitrary baselines severely harms
transferability as the number of baselines increases. This is
because in this case, the sign of the integration path (xt − b)
does not necessarily align with the sign of the gradient
∂f (xt +α·(xt −b))
∂xt . As a result, when the signs of correspond-
ing elements between the two are completely opposite, the
gradient direction will be most severely disrupted, leading to
opposite update direction and deteriorating transferability.
To avoid such a conflict between the integration path and
gradient, we define the Monotonic Integration Path and give
a proposition (see proof in Appendix) as follows:
Definition 1 (Monotonic Integration Path) Consider an
integration path consisting of a sequence of interpolated
points (x0, ..., xNI −1). For any interpolated point xk, if the
following conditions hold: 1) ∀s < k, (xs)i ≤ (xk)i; 2)
∀m > k, (xm)i ≥ (xk)i, where 0 ≤ s < k < m ≤ NI − 1
and 0 ≤ i ≤ C · H · W , then this path is called a Monotonic
Integration Path.
Proposition 1 The integration path should be a Monotonic
Integration Path when using integrated gradients to generate
adversarial examples in transferable attacks.
Definition 1 ensures that the elements of earlier interpo-
lated points in the sequence are always less than or equal to
the corresponding elements of the later interpolated points.
Proposition 1 engages that the signs of the elements in the
gradients during the adversarial example generation process
are not altered by the integration path, since all elements of
(xt − b) are positive. Definition 1 also explains the enhanced
transferability by using a black image baseline, as in the ex-
isting method, MIG (Ma et al. 2023), which naturally forms
a monotonic integration path. In contrast, using integration
paths constructed by arbitrary baselines, such as noisy im-
ages, does not adhere to the above definition.
Inspired by the Randomized Quantization method (Wu
et al. 2023), we propose a Lower Bound Quantization (LBQ)
method to generate baselines that conform to Proposition 1,
i.e., all elements of the baseline LBQ(xt) are less than or
equal to xt. Specifically, LBQ is implemented as follows:
1. Convert each channel of xt into a one-dimensional vec-
tor, with the elements of each channel’s vector sorted in
ascending order of value.
2. Randomly select NR −1 (2 ≤ NR) divisions to split each
vector into NR regions and replace all elements in each
region with the minimum value of that region.
3. Convert the above-processed vectors of each channel
back to the original dimensions of each channel.
(a)
(b)
Minimum MaximumRandom Divisions
Region 1 Region NR
Input Baseline 1 Baseline 2 Baseline 3
……
Element
Figure 4: (a) Lower Bound Quantization (LBQ) quantizes all
elements in each region to their minimum value, resulting in
(b) baseline images that enforce monotonic paths.
Figure 4 illustrates LBQ and visualizes some examples of
the generated image baselines. We term MuIG with the
above monotonic integration paths as Multiple Monotonic
Integrated Gradients (MuMoIG).
Attack with Diversified Integration Paths
After ensuring the monotonicity of multiple integration
paths, we further look at the properties of interpolated points
along the path. Specifically, we compute the cosine similar-
ity of interpolated points. Figure 5 shows that gradients cal-
culated at a sequence of interpolated points lack diversity,
as the cosine similarity between the gradients at adjacent
positions is very high. Accumulating such similar gradients
using Eq. 3 cannot effectively reduce the overfitting to the
surrogate model f , because these gradients provide limited
information in the high-dimensional space.
To address this limitation, we follow previous work
(Zhang et al. 2024) to apply input transformations to reduce
the cosine similarity of gradients as follows:
M uM oDIGall(xt)i = ET (Eb|T (IGall(xt)i)), (5)
where T denotes the input transformations, and all diver-
sified paths are kept no matter if they satisfy monotonic-
ity. This forms the Multiple Monotonic Diversified Inte-
grated Gradientsall (MuMoDIGall). To ensure sufficient gra-
dient diversity, the transformation typically contains com-
posite operations, from which one operation is randomly se-
lected each time. Here, we follow the common practice of
using two simple transformations: the resizing and padding
(RP) (Xie et al. 2019) and the affine transformation (AF),
selected with equal probability.
Furthermore, it is easy to notice that the integration paths
from transformed inputs to the input cannot be guaranteed
to be monotonic, violating our Proposition 1. Therefore, we
discard such non-monotonic paths, and Eq. 5 becomes:
M uM oDIG(xt)i = ET (Eb|T (IGmo(xt)i)), (6)
which can be approximated with Monte Carlo Sampling by:
M uM oDIG(xt)i ≈ I ·
NT∑
p=0
NB −1∑
q=0
(IGmo(xt)p,q )i, (7)
Figure 5: The cosine similarity calculated between the gra-
dients at 10 interpolated points along a straight path.
where I = 1 (NT +1)·NB , with NT as the number of sampled
transformations and NB as the number of sampled baselines.
Here, a fixed identity transformation is also applied to the
input image, except for the NT extra transformations. After
all the above steps, we achieve the ultimate version of our
method, Multiple Monotonic Diversified Integrated Gradi-
ents (MuMoDIG).
Similar to MIG (Ma et al. 2023), our MuMoDIG is also
integrated with the momentum term (Dong et al. 2018) to
further boost transferability. In this case, the above I can be
omitted as it cancels out during gradient normalization. We
also find that using − log f (x) instead of −f (x) for the loss
function yields a slightly better performance for both our
and existing IG-based attacks.
IG for Interpretability vs. for Transferabability
Here, we shed more light on the fundamental differences
between using IG in model interpretability and transferable
attacks. In general, IG in model interpretability focuses on
providing better visual explanations by prioritizing the over-
all magnitude of the product between gradients and the inte-
gration path. Differently, transferable attacks aim to disrupt
predictions, making the sign of the gradient direction more
crucial than the product’s magnitude.
Specific weaknesses of directly using advanced IG tech-
niques, such as BlurIG, GIG, and IDGI, in transferable at-
tacks include: 1) BlurIG employs a sequence of blurred im-
ages as baselines, encountering a similar issue as discussed
in MuIG: they fail to form a monotonic integration path;
2) GIG and IDGI, although with black images as baselines,
face the same issue as MuMoDIGall: while the straight line
connecting their starting and ending points forms a mono-
tonic integration path, the actual integration paths in be-
tween cannot guarantee monotonicity.
Attack RN-18 RN-101 RNX-50 DN-121 ViT-B PiT-B Vis-S Swin-T AT HGD NRP Bit JPEG Mean
MIG 100.0* 55.8 62.3 87.5 20.6 33.6 45.8 49.8 45.8 46.3 42.5 60.2 59.0 50.8
MuIG (NB = 6, NI = 6) 18.6* 6.6 9.3 14.1 3.5 5.7 6.8 9.1 40.7 5.8 23.9 13.3 23.8 13.6
MuMoIG (NB = 1, NI = 6) 100.0* 59.2 64.3 91.4 23.1 35.3 49.3 51.7 45.4 50.0 42.7 60.8 62.6 53.0
MuMoIG (NB = 6, NI = 6) 100.0* 64.4 70.5 94.3 25.9 36.2 53.4 55.4 46.6 54.4 45.0 64.5 66.1 56.4
MuMoDIGall 99.8* 70.6 74.0 94.6 33.6 45.5 61.6 61.0 47.6 64.4 47.8 68.4 69.9 61.6
MuMoDIG 100.0* 85.3 86.9 97.8 43.5 57.0 73.6 75.1 51.9 89.7 60.7 85.2 80.8 73.9
Table 1: Attack success rates (%) of gradually refining MIG (Ma et al. 2023) to form our ultimate attack, MuMoDIG. The
surrogate model is RN-18, and the “Mean” column excludes the white-box results marked with *.
Surrogate Attack RN-18 RN-101 RNX-50 DN-121 ViT-B PiT-B Vis-S Swin-T AT HGD NRP Bit JPEG Mean
RN-18
MIG 100.0* 55.8 62.3 87.5 20.6 33.6 45.8 49.8 45.8 46.3 42.5 60.2 59.0 50.8
GRA 100.0* 58.2 64.0 90.9 25.3 33.3 47.2 56.9 50.0 51.5 49.6 64.0 64.1 54.6
SSA 100.0* 58.3 62.8 90.9 25.0 35.9 47.2 53.0 47.1 50.8 48.3 63.7 66.7 54.1
SIA 100.0* 81.2 84.6 98.2 36.9 50.4 70.1 71.4 47.6 70.0 49.8 75.5 70.4 67.2
MuMoDIG 100.0* 85.3 86.9 97.8 43.5 57.0 73.6 75.1 51.9 89.7 60.7 85.2 80.8 73.9
DN-121
MIG 85.1 65.6 69.7 100.0* 30.1 40.9 55.9 54.9 44.6 58.2 45.3 64.2 61.1 57.5
GRA 95.3 82.5 85.0 100.0* 46.9 58.5 70.7 71.5 53.5 80.6 64.6 78.6 77.9 72.5
SSA 94.8 83.0 83.8 100.0* 43.5 56.1 71.1 70.4 47.6 77.8 60.4 77.1 77.3 70.7
SIA 97.2 86.7 90.1 100.0* 43.5 59.6 77.4 73.4 47.5 80.9 53.8 79.6 72.8 72.1
MuMoDIG 97.2 88.7 90.2 100.0* 49.1 63.3 78.8 75.5 47.8 87.9 57.8 82.4 78.2 75.0
MN-v3
MIG 69.2 30.0 35.8 60.0 20.1 26.7 35.0 39.8 46.8 46.3 34.3 45.0 48.7 41.4
GRA 75.0 32.6 38.7 61.5 21.4 27.8 35.0 43.2 50.8 51.5 38.9 49.3 54.5 44.6
SSA 71.6 28.1 35.9 61.4 17.6 24.4 31.7 38.4 49.1 50.8 37.2 46.3 53.9 42.0
SIA 84.4 43.4 48.8 75.9 26.9 37.2 48.4 52.2 50.3 70.0 40.6 57.9 56.9 53.3
MuMoDIG 88.6 52.4 57.0 80.9 36.4 46.8 57.2 62.4 51.7 89.7 47.3 66.2 65.4 61.7
PiT-T
MIG 70.0 38.6 44.3 64.5 32.2 43.5 46.0 56.6 45.9 35.7 37.8 54.3 55.4 48.1
GRA 86.9 61.5 66.2 82.2 57.1 68.2 68.9 77.8 52.6 58.2 57.9 74.3 72.0 68.0
SSA 84.2 55.7 61.2 77.8 46.3 60.2 62.4 72.0 49.4 53.6 51.3 68.9 71.1 62.6
SIA 93.7 71.9 76.7 88.8 64.2 77.2 79.8 84.3 51.8 64.2 55.0 80.7 74.6 74.1
MuMoDIG 92.5 74.8 79.0 90.5 69.5 80.3 80.9 86.9 53.5 73.9 59.3 83.4 78.4 77.1
DeiT-T
MIG 66.4 36.0 41.6 61.6 56.2 39.6 46.3 68.6 45.3 31.3 39.8 56.3 57.0 49.7
GRA 81.2 52.6 59.5 77.1 77.0 60.5 65.8 83.6 50.9 49.7 56.2 73.2 72.5 66.1
SSA 79.0 48.2 54.2 73.0 70.9 52.6 58.9 78.5 49.3 45.6 50.2 68.5 71.3 61.6
SIA 90.4 70.0 75.8 87.8 83.3 79.8 83.5 90.2 52.0 64.8 58.3 82.8 77.2 76.6
MuMoDIG 91.6 73.8 77.5 89.3 83.8 82.4 84.8 90.9 53.8 73.4 63.2 84.2 80.8 79.2
Swin-T
MIG 47.2 25.5 32.4 42.1 23.7 33.5 41.9 98.8* 42.9 19.9 28.7 45.7 45.2 35.7
GRA 83.0 69.9 74.4 80.8 73.7 81.3 84.4 98.6* 51.8 66.1 69.1 80.5 78.4 74.5
SSA 80.4 66.2 70.2 79.8 64.3 75.1 82.4 98.9* 47.5 61.9 62.5 78.2 77.7 70.5
SIA 79.3 67.1 72.7 80.8 59.0 79.5 85.2 98.7* 45.3 54.9 48.2 77.0 68.1 68.1
MuMoDIG 82.8 73.4 76.9 84.3 67.6 82.7 85.2 98.3* 46.9 66.3 53.5 82.0 73.9 73.0
Table 2: Attack success rates (%) of our MuMoDIG vs. state-of-the-art transformation-based attacks. For defenses, AT uses
RN-50, HGD uses its default setting, and NRP, JPEG, and Bit results are averaged on eight target models. The results with
underlined in the ”Mean” columns are the second best, and the “Mean” column excludes the white-box results marked with *.
```

## 原文图表

![fig2-integration-paths.png · PDF 第 3 页](assets/fig2-integration-paths.png)
![fig3-high-curvature.png · PDF 第 3 页](assets/fig3-high-curvature.png)
![fig4-lbq-baselines.png · PDF 第 4 页](assets/fig4-lbq-baselines.png)
![fig5-gradient-cosine.png · PDF 第 4 页](assets/fig5-gradient-cosine.png)
![page-03-image-01.png · PDF 第 3 页](assets/page-03-image-01.png)
![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](assets/page-04-image-02.png)
![page-04-image-03.png · PDF 第 4 页](assets/page-04-image-03.png)
![page-04-image-04.png · PDF 第 4 页](assets/page-04-image-04.png)
![page-04-image-05.png · PDF 第 4 页](assets/page-04-image-05.png)

<!-- pdf-extraction:end -->
