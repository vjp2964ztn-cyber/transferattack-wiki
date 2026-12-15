---
type: Input transformation-based
title: Method
description: 方法给出两个算子（Local Scaling 的分块拉伸-收缩、Projection 的全局相干透视形变）与 MI-FGSM 上的多视图梯度聚合，另给出前端响应关系的 T-FRDM 诊断指标（Gap / Corr）与「统一 N」的公平性论证；更新规则本身未改，改动全部在梯度估计点。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T06:08:12+00:00'
paper_title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
section: method
resource: paper.pdf#page=4
sources:
- id: pdf
  resource: paper.pdf#page=4
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2511.17688v2
  title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=4)

<!-- pdf-extraction:start -->

## 原文

```text
3 Methods
3.1 Preliminary Study:
Transformation-induced Front-
end Responses
Input transformation-based attacks have been widely
used to improve adversarial transferability. Existing
explanations involve attention-response diversity, se-
mantic preservation, hypothesis-space augmentation,
transformation-distribution exploration, and cross-
model feature consistency [56, 8, 52, 48, 23, 12, 15,
24, 3]. These studies suggest that the effect of input
transformations cannot be fully characterized by in-
put appearance alone. Motivated by this, we examine
how transformed views are encoded by heterogeneous
front-ends.
Specifically, for each clean image x, we generate
transformed views {Ti(x)}N i=1, and feed both the
clean image and transformed views into a CNN model
and a ViT model. We then extract their early front-
end features and convert them into response maps.
For CNN features with shape [C, H, W ], we average
the channel-wise activation magnitude to obtain a
spatial response map. For ViT features with shape
[P, C], where P denotes the number of patch tokens,
we remove the class token, reshape patch tokens into
a spatial grid, and average the embedding-wise acti-
vation magnitude. The resulting response maps are
upsampled and overlaid on the corresponding inputs
for qualitative comparison.
As shown in Fig. 1, CNN and ViT front-ends of-
4
Clear Image
 DecoWA
CNN
response
ViT
response
Input
view
OPS SIA CWT SID FRO(Ours)
Figure 1: Preliminary study of transformation-
induced front-end responses. For the same clean
image and transformed views, CNN and ViT front-
ends often emphasize partially overlapping object-
related regions. Transformation-induced CNN re-
sponse changes can also be partially reflected in the
ViT front-end around similar object parts, bound-
aries, or local structures.
ten emphasize partially overlapping object-related re-
gions, such as salient object parts, boundaries, high-
contrast textures, and local structures. More im-
portantly, this partial correspondence remains visi-
ble under transformed views. Different transformed
views induce different response regions in the CNN
front-end, and some of these changes are also reflected
in the ViT front-end around similar object parts or
structural cues.
These observations indicate that transformation-
induced source-front-end response differences may
contain spatial or structural factors that are also re-
flected by a heterogeneous target front-end. There-
fore, we further examine whether the response rela-
tions induced among transformed views are preserved
across source and target front-ends.
3.2 Motivation
The preliminary study suggests that transformed
views may induce source-front-end response differ-
ences that are not completely isolated from hetero-
geneous target front-ends. We next explain why this
observation is relevant to adversarial transferability.
Our motivation starts from the ensemble view of
transfer attacks. Ensemble-based attacks improve
transferability by aggregating gradients from multi-
ple members, where member diversity provides com-
plementary optimization directions and aggregation
tends to retain attack-relevant components that are
stable across members while suppressing member-
specific components [27, 7]. Thus, transferability is
not determined by diversity alone, but by whether the
optimized perturbation preserves components that
remain effective beyond a particular source member.
Input transformation-based attacks can be inter-
preted as a functional implicit ensemble. Given a
source model fs and transformations {Ti}N i=1, the at-
tack optimizes
max
δ
1
N
N∑
i=1
L (fs(Ti(x + δ)), y) , (1)
which corresponds to a set of transformed source
members:
Es = {fs ◦ Ti}N i=1. (2)
Here, input transformations do not create indepen-
dently trained models. Each implicit member is the
composite function fs ◦ Ti.
To analyze how transformation-induced differences
are perceived by the source model, we decompose the
source model as
fs = gs ◦ hs, (3)
where hs is the source-model front-end feature ex-
tractor and gs is the remaining classifier. Each trans-
formed member becomes
fs ◦ Ti = gs ◦ hs ◦ Ti. (4)
Thus, Ti introduces input variation, while hs ◦ Ti
describes how this variation is encoded into source-
front-end responses.
Inspired by the ensemble view above, we fur-
ther clarify where member differences arise in in-
put transformation-based attacks. In conventional
ensemble attacks, different members usually corre-
spond to different model parameters or architectures.
Their diversity provides complementary gradient di-
rections, and gradient aggregation can reduce over-
fitting to a single source member, thereby improv-
ing adversarial transferability. In contrast, input
5
transformation-based attacks use the same source
model fs for all transformed views. Therefore, the
implicit members {fs ◦ Ti}N i=1 do not differ in inde-
pendently learned model parameters.
After decomposing fs = gs ◦hs, each implicit mem-
ber can be written as gs ◦ hs ◦ Ti. Since gs is shared
across all implicit members, the effective member dif-
ferences mainly arise from the transformation Ti and
how the shared source front-end hs encodes the trans-
formed input. In this sense, the diversity of the im-
plicit ensemble is not model-parameter diversity, but
transformation-induced front-end response diversity.
Based on this view, we do not claim that front-end
responses themselves are the direct source of trans-
ferability. Instead, we argue that transformation-
induced front-end response differences constitute the
effective differences among implicit ensemble mem-
bers. When these differences provide non-redundant
gradient directions and are not purely source-specific,
their aggregation is more likely to produce pertur-
bation components that remain effective across ar-
chitectures. We refer to the response factors associ-
ated with such cross-architecture relevance as target-
relevant response factors.
In the following analysis, we instantiate this for-
mulation in a CNN-to-ViT transfer setting, where
fs = fCNN and ft = fViT. The target ViT is used
only for diagnostic analysis and is never involved in
perturbation optimization. Since CNN and ViT ac-
tivations have different forms and dimensions, we do
not directly align raw features. Instead, we compare
the response relations induced among the same trans-
formed views within each front-end. If the response
relation formed by
{hCNN(Ti(x))}N i=1 (5)
has a smaller gap to the response relation formed by
{hViT(Ti(x))}N i=1, (6)
then the transformation-induced source-front-end
differences are more likely to contain cross-front-end-
preserved response factors.
It is worth noting that cross-front-end response
preservation is not a sufficient condition for transfer-
ability. A small response-geometry gap is meaningful
only when the transformed views also induce non-
trivial source-side response diversity. Therefore, the
motivation above does not directly prescribe a spe-
cific transformation operator. Instead, it points to a
design principle: input transformations should per-
turb front-end response factors that are likely to be
meaningful for both the source and target architec-
tures. In the next subsection, we identify such shared
front-end factors and explain how they motivate the
design of FRO.
3.3 Shared Front-end Factors for
Cross-architecture Consistency
To make the above motivation operational, we iden-
tify two front-end factors that are commonly involved
in both CNN and ViT feature encoding: local con-
tent sampling and spatial organization. These factors
are not intended to claim that CNNs and ViTs pro-
cess images in the same way. Instead, they describe
two common entry points through which an input
transformation can affect the early encoding behav-
ior of both architectures. This view is consistent with
representation studies showing that ViTs differ from
CNNs in their internal representation structure, while
still preserving spatial information [36].
The first factor is local content sampling. A CNN
front-end aggregates local patterns through convolu-
tional receptive fields, so its response at each spatial
location is affected by local scale, texture density,
boundary position, and the arrangement of nearby
structures. A ViT front-end follows a different mech-
anism, but it also starts from local patch tokens by
partitioning the image into patches and embedding
them into a token sequence [10]. Therefore, the con-
tent contained within each patch region, as well as
the distribution of local structures across neighboring
patches, can also affect the early ViT response. Al-
though CNNs and ViTs organize features differently,
both front-ends are sensitive to how local contents
are sampled and presented.
The second factor is spatial organization. CNNs
preserve spatial structure through feature maps,
where neighboring activations correspond to neigh-
boring image regions. ViTs preserve spatial infor-
mation through patch order and positional encoding,
6
and self-attention further models relationships among
patch tokens. Window-based and hierarchical vision
Transformers also emphasize local windows, shifted-
window interactions, and multi-scale spatial organi-
zation [28, 6]. Therefore, global geometry, object
shape, part arrangement, and low-frequency layout
can influence the front-end responses of both archi-
tectures. Transformations that modify spatial orga-
nization in a globally coherent manner may induce
response changes that are less tied to one specific ar-
chitecture.
Based on these considerations, FRO designs two
complementary operators from the above shared
front-end factors. The Local Scaling Operator targets
local content sampling by stretching and shrinking lo-
cal image regions, thereby changing local scale, tex-
ture density, boundary position, and receptive-field
or patch-level contents while preserving the overall
image size. The Projection Operator targets spatial
organization by applying a globally coherent perspec-
tive deformation, thereby changing global geometry,
object shape, and spatial layout. These two operators
are not used to directly optimize the target model
or minimize the cross-front-end gap during pertur-
bation generation. Rather, they aim to induce non-
redundant source-front-end response variations that
are more likely to contain cross-front-end-consistent
response factors.
3.4 Frontend Response-oriented
Transformation Operators
Based on the shared front-end factors discussed
above, we construct transformed views with two com-
plementary operators: a Local Scaling Operator and
a Projection Operator. The Local Scaling Opera-
tor targets local content sampling by changing lo-
cal scale, texture density, boundary positions, and
receptive-field or patch-level contents. The Projec-
tion Operator targets spatial organization by intro-
ducing globally coherent geometric deformation. To-
gether, these operators are expected to induce non-
redundant front-end response variations for gradient
aggregation.
3.4.1 Local Scaling Operator
To induce local front-end response variations, we in-
troduce a Local Scaling Operator that stretches and
shrinks image regions along the spatial dimensions.
Instead of applying a global transformation to the
whole image, this operator first partitions the input
into several local blocks and then randomly adjusts
their spatial lengths while preserving the overall im-
age size. In this way, local scale, texture density,
boundary position, and receptive-field or patch-level
contents are changed without destroying the global
image layout.
Given an adversarial input x + δ ∈ RC×H×W , we
first sample M segmentation points with two con-
straints: each point should keep at least a border
distance db from the image boundary, and any two
segmentation points should be separated by at least
dp. For a spatial dimension with length L, the sorted
segmentation points are denoted as
0 = psort 0 < psort 1 < · · · < psort M < psort M +1 = L. (7)
These points divide the input into M + 1 blocks:
Bi = slice
(
x + δ, psort i−1 : psort i ) , i = 1, . . . , M + 1,
(8)
with the original block length
li = psort i − psort i−1 . (9)
Here, M is the number of segmentation points, db is
the border distance, dp is the minimum interval be-
tween segmentation points, and L denotes the length
of the current spatial dimension.
For each block, we sample a random scaling score si
from a uniform distribution controlled by the range-
to-center ratio r:
si ∼ U
( 1 − r/2
2 , 1 + r/2 2 ) , i = 1, . . . , M + 1.
(10)
The scores are normalized to obtain the target length
proportion:
wi = si ∑M +1
j=1 sj
. (11)
The target length of each block is then computed as
ˆli = round(L · wi). (12)
7
Clear Image x
Clear Image x
Disturbance δ
Disturbance δ
ModelModel
Pixel-wise
Addition
Pixel-wise
Addition
Update the adversarial perturbation
x+δ
1( ( ), , )t t tclip sign g    −= + −

Block Stretch and
Shrink
Block Stretch and
Shrink
Block Stretch and
Shrink
Block Stretch and
Shrink
Block Stretch and
Shrink
Block Stretch and
Shrink
Block Stretch and
Shrink
Transformation
Results
Block Stretch and
Shrink
Block Stretch and
Shrink
Transformation
Results
Figure 2: Overview of the frontend-response-oriented transformed-view generation framework. Given a clean
image x and adversarial perturbation δ, the perturbed input x + δ is processed by complementary trans-
formation operators, including local block stretch-and-shrink and globally coherent projection deformation.
The resulting transformed views are fed into the source model to obtain gradient components, which are
aggregated to update the adversarial perturbation.
An adjustment operation Adj(·) ensures that all tar-
get lengths are positive integers and their sum equals
L:
(l′ 1, . . . , l′ M +1) = Adj(ˆl1, . . . , ˆlM +1),
M +1∑
i=1
l′ i = L.
(13)
Here, r controls the sampling range of scaling scores,
wi is the normalized target length proportion, ˆli is the
rounded target length, and l′ i is the adjusted target
length.
Each block is resized to its adjusted target length
by bilinear interpolation:
B′ i = Interp(Bi, l′ i), (14)
and the transformed output along this dimension is
obtained by concatenating all resized blocks:
˜x = Concat(B′ 1, B′ 2, . . . , B′ M +1). (15)
The same operation can be applied along both height
and width dimensions to generate the final locally
scaled transformed image.
This operator preserves the overall image size while
introducing local stretch-and-shrink variations. As
a result, it provides transformed views that induce
front-end response variations associated with local
scale, texture density, and receptive-field or patch-
level structures.
3.4.2 Projection Operator
To induce global front-end response variations, we in-
troduce a Projection Operator that applies a coherent
perspective deformation to the entire image. Given
an adversarial input x + δ ∈ RC×H×W , we represent
the image plane using four normalized corner points
P = {(−1, −1), (1, −1), (1, 1), (−1, 1)}. (16)
A projection instance is controlled by a tilt angle
α, a projection-axis angle θ, and a virtual focal length
fp, where
α ∼ U (−αmax, αmax), θ ∼ U (0, 2π), αmax = π 180 Amax.
(17)
8
Here, Amax controls the maximum tilt angle and fp
controls the strength of the perspective effect. These
parameters define a perspective projection function
Πα,θ,fp (·), which maps the source corner set P to a
target corner set
P ′ = {p′ i}4 i=1, p′ i = Πα,θ,fp (pi), pi ∈ P. (18)
Unlike independently perturbing the four corners,
this projection is generated from a shared geomet-
ric parameterization, so the resulting deformation re-
mains globally coherent.
Given the corner correspondence P → P ′, we es-
timate a homography matrix H ∈ R3×3 by Direct
Linear Transform. The homography satisfies
λi
[p′ i
1
]
= H
[pi
1
]
, i = 1, . . . , 4, (19)
where λi is a non-zero scale factor.
The transformed image is then generated by in-
verse warping. For each output coordinate q′ =
(u′, v′, 1)⊤, the corresponding source coordinate is
computed as
q = H−1q′
(u, v) =
( qx
qz
, qy
qz
)
.
(20)
The output pixel is obtained by bilinear sampling
from x+δ. During inverse warping, some source coor-
dinates may fall outside the valid image domain. We
handle these locations with reflection padding before
bilinear sampling:
(ur , vr ) = Reflect(u, v), ˜x(u′, v′) = Bilinear (x + δ, (ur , vr )) .
(21)
For coordinates inside the valid domain, (ur , vr ) =
(u, v). This boundary handling avoids black artifacts
caused by zero padding and keeps the image bound-
ary visually continuous.
Since the same homography is applied to all pix-
els, the generated view changes the global geometry,
spatial layout, object shape, and low-frequency struc-
ture of the input. As a result, it provides transformed
views that induce front-end response variations asso-
ciated with global geometry and spatial layout, com-
plementing the local response variations introduced
by the Local Scaling Operator.
3.4.3 Transformed-view Generation
At the t-th iteration, we apply the Local Scaling Op-
erator and the Projection Operator to the current
perturbed image x + δt. After sampling these two
operators N times, we obtain the transformed-view
set:
TN (x + δt) =
{
˜x(k) t
}N
k=1
. (22)
Each transformed sample is generated by sequen-
tially applying the Local Scaling Operator and the
Projection Operator:
˜x(k) t = T (k) Proj
(
T (k) LS (x + δt) ) , k = 1, . . . , N. (23)
Here, T (k) LS denotes the k-th sampled Local Scaling
Operator, and T (k) Proj denotes the k-th sampled Pro-
jection Operator. The resulting set TN (x+δt) is used
for gradient aggregation in the current iteration.
3.5 Perturbation Generation
Given the transformed-view set TN (x + δt) =
{˜x(k) t }N k=1, we compute the average loss over all trans-
formed samples:
Jt = 1 N
N∑
k=1
J
(
fs(˜x(k) t ), y ) . (24)
The corresponding average gradient is
¯∇t = ∇δ Jt = 1 N
N∑
k=1
∇δ J
(
fs(˜x(k) t ), y ) , (25)
where fs is the source model, J (·, ·) is the attack loss,
y is the ground-truth label, and N is the number of
transformed views used for gradient aggregation.
We update the perturbation using MI-FGSM. The
perturbation and accumulated momentum are initial-
ized as δ0 = 0 and g0 = 0. At the t-th iteration, the
momentum is updated by
gt = µgt−1 +
¯∇t
∥ ¯∇t∥1 , (26)
9
where µ is the momentum decay factor. The pertur-
bation is then updated as
δt+1 = clip[−ϵ,ϵ] (δt + η · sign(gt)) , (27)
where ϵ is the perturbation budget and η = ϵ/T is
the step size. After T iterations, the final adversarial
example is
xadv = clip[0,1] (x + δT ) . (28)
3.6 Transformation-induced Frontend
Response Relation Gap
Input transformation-based attacks usually generate
multiple transformed views to improve transferabil-
ity. However, the effect of these transformed views
is closely related to how they interact with the front-
end representations of different architectures. In this
work, we focus on the response discrepancy between
CNN-based and ViT-based front-ends. Since these
two types of architectures organize visual informa-
tion in different forms, directly comparing their raw
feature activations is not suitable. CNN-based front-
ends usually produce convolutional feature maps with
local spatial aggregation, while ViT-based front-ends
represent images through patch tokens and Trans-
former blocks. Therefore, their feature dimensions,
spatial organizations, and response scales are not nat-
urally aligned.
To compare heterogeneous front-ends in a unified
way, we introduce a relation-level comparison based
on representational similarity analysis. Instead of di-
rectly aligning raw front-end features, we compare
the response relation structures induced by the same
set of transformed views. Let x denote the origi-
nal image, and let {Ti(x)}N i=1 denote a set of trans-
formed views generated from x. We use hCNN and
hViT to denote representative CNN-based and ViT-
based front-end operators, respectively. In our im-
plementation, they are instantiated by the front-end
layer of ResNet-18 and the early block of ViT-B/16.
For each transformed view Ti(x), we first compute
its front-end response displacement with respect to
the original image:
∆h i = h(Ti(x)) − h(x), (29)
where h ∈ {hCNN, hViT}. The displacement ∆h i de-
scribes how the i-th input transformation changes the
front-end response of the original image under a given
architecture.
Based on these response displacements, we con-
struct a transformation-induced front-end response
dissimilarity matrix, denoted as T-FRDM. For a
given front-end h, each element of the matrix is de-
fined as
Rh[i, j] = d(∆h i , ∆h j ), (30)
where d(·, ·) measures the response-relation distance
between the i-th and j-th transformed views.
Considering that CNN-based and ViT-based front-
ends may have different response scales, we adopt a
normalized coupled response distance:
d(∆h i , ∆h j ) = means,c
(
∆h i (s, c) − ∆h j (s, c) )2
τh + ϵnum
, (31)
where s denotes the spatial location for convolutional
feature maps or the patch-token index for ViT fea-
tures, c denotes the channel or embedding dimension,
and ϵnum is a small constant for numerical stability.
The normalization factor τh is computed as
τh = meani,s,c
(
∆h i (s, c) )2 . (32)
This normalization reduces the influence of
architecture-dependent response-scale differences.
Since the distance term jointly reflects response
magnitude and response direction, the coupled
response distance provides an integrated description
of the front-end response relation induced by input
transformations.
For the same set of transformed views, we obtain
two T-FRDMs:
RCNN = RhCNN , RViT = RhViT . (33)
Although the original feature spaces of CNN-based
and ViT-based front-ends are heterogeneous, RCNN
and RViT have the same size N × N , because they
both describe pairwise relations among the same
transformed views. Therefore, the comparison is per-
formed in the relation space rather than the raw fea-
ture space.
10
……… ……
1 ( ( )) ( )CNN C N N i C N Nh T x h x =−
CNN
N
1
CNN
2
CNN
2
CNN
…
CNN
N
1
CNN
2
CNN …
Response displacement vectors Response displacement vectors
( ( ), ( ))CNN ViTCorr corr vec R vec R=
||CNN ViTGap mean R R=−
Compare relation
structures instead of raw
heterogeneous features
…
Transformed views of 𝑥Original
image 𝑥
1 ( ( ) ) ( )V iT V iT i V iTh T x h x =−
Quantitative Indicators
1 ()Tx
2 ()Tx
3 ()Tx
()NTx
CNN front-end ViT front-end
CNNh
ViTh
Figure 3: Illustration of the RSA-based CNN–ViT front-end response relation gap. The same transformed
views are fed into representative CNN-based and ViT-based front-ends. Instead of comparing raw heteroge-
neous features, we construct transformation-induced front-end response dissimilarity matrices and compare
their relation structures using coupled gap and correlation.
We then define the coupled front-end response re-
lation gap as
Gap = meani̸=j |RCNN[i, j] − RViT[i, j]| . (34)
A smaller Gap indicates that the response relations
induced in the CNN-based front-end are more consis-
tently preserved in the ViT-based front-end.
In addition, we compute the response-relation cor-
relation:
Corr = corr ({RCNN[i, j]}i̸=j , {RViT[i, j]}i̸=j ) . (35)
A higher Corr indicates that the two front-ends pre-
serve more similar relative relation structures among
the transformed views.
Figure 3 illustrates the proposed RSA-based front-
end response relation gap. Given the same trans-
formed views, we compute their response displace-
ments in CNN-based and ViT-based front-ends, con-
struct the corresponding T-FRDMs, and then mea-
sure the discrepancy and correlation between the
two relation matrices. This design avoids directly
comparing heterogeneous raw features and instead
compares transformation-induced response relation
structures. Since the coupled response distance
jointly captures response direction and response mag-
nitude, it provides an integrated measure of cross-
architecture front-end response consistency.
3.7 Evaluating Input Transformation-
based Methods under a Unified
Implicit Ensemble Size
Following the front-end-response ensemble formula-
tion in Sec. 3.2, we define the implicit ensemble size
N as the number of transformed views used for gradi-
ent aggregation at each optimization step. Given the
11
current perturbed input x + δt, an attack constructs
TN (x + δt) = {Ti(x + δt)}N i=1 , (36)
which induces the front-end response set
HN (x + δt) = {h(Ti(x + δt))}N i=1 . (37)
The averaged gradient is computed as
¯gt = 1 N
N∑
i=1
∇δ L (g(h(Ti(x + δt))), y) . (38)
Thus, N controls both the number of transformed
views and the number of front-end responses involved
in each update.
Using a unified N is necessary for fair compari-
son. Otherwise, performance differences may come
from ensemble scale rather than transformation de-
sign. A larger N introduces more transformed views,
front-end responses, and model evaluations, making
it difficult to attribute gains to the transformation
strategy itself.
The value of N also reflects how a transformation
family scales. Complementary views may improve
gradient stability, redundant views may lead to sat-
uration, and excessively distorted or weakly related
views may weaken the averaged gradient. Therefore,
unless otherwise specified, all input transformation-
based methods are evaluated under the same implicit
ensemble size N , with runtime and memory cost re-
ported separately.
```

## 原文图表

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
![page-05-image-16.png · PDF 第 5 页](assets/page-05-image-16.png)
![page-05-image-17.png · PDF 第 5 页](assets/page-05-image-17.png)
![page-05-image-18.png · PDF 第 5 页](assets/page-05-image-18.png)
![page-05-image-19.png · PDF 第 5 页](assets/page-05-image-19.png)
![page-05-image-20.png · PDF 第 5 页](assets/page-05-image-20.png)
![page-05-image-21.png · PDF 第 5 页](assets/page-05-image-21.png)
![page-08-image-01.png · PDF 第 8 页](assets/page-08-image-01.png)
![page-08-image-02.png · PDF 第 8 页](assets/page-08-image-02.png)
![page-08-image-03.png · PDF 第 8 页](assets/page-08-image-03.png)
![page-08-image-04.png · PDF 第 8 页](assets/page-08-image-04.png)
![page-08-image-05.png · PDF 第 8 页](assets/page-08-image-05.png)
![page-08-image-06.png · PDF 第 8 页](assets/page-08-image-06.png)
![page-08-image-07.png · PDF 第 8 页](assets/page-08-image-07.png)
![page-08-image-08.png · PDF 第 8 页](assets/page-08-image-08.png)
![page-08-image-09.png · PDF 第 8 页](assets/page-08-image-09.png)
![page-08-image-10.png · PDF 第 8 页](assets/page-08-image-10.png)
![page-08-image-11.png · PDF 第 8 页](assets/page-08-image-11.png)
![page-08-image-12.png · PDF 第 8 页](assets/page-08-image-12.png)
![page-08-image-13.png · PDF 第 8 页](assets/page-08-image-13.png)
![page-08-image-14.png · PDF 第 8 页](assets/page-08-image-14.png)
![page-11-image-01.png · PDF 第 11 页](assets/page-11-image-01.png)
![page-11-image-02.png · PDF 第 11 页](assets/page-11-image-02.png)
![page-11-image-03.png · PDF 第 11 页](assets/page-11-image-03.png)
![page-11-image-04.png · PDF 第 11 页](assets/page-11-image-04.png)
![page-11-image-05.png · PDF 第 11 页](assets/page-11-image-05.png)
![page-11-image-06.png · PDF 第 11 页](assets/page-11-image-06.png)
![page-11-image-07.png · PDF 第 11 页](assets/page-11-image-07.png)
![page-11-image-08.png · PDF 第 11 页](assets/page-11-image-08.png)
![page-11-image-09.png · PDF 第 11 页](assets/page-11-image-09.png)

<!-- pdf-extraction:end -->
