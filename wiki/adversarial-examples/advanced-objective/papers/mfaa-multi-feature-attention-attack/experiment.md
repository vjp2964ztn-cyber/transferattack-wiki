---
type: Advanced objective
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T08:11:05+00:00'
paper_title: Enhancing the Transferability of Adversarial Attacks via Multi-Feature Attention
section: experiment
resource: paper.pdf#page=7
sources:
- id: pdf
  resource: paper.pdf#page=7
  title: 原始 PDF
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=7)

<!-- pdf-extraction:start -->

## 原文

```text
V. EXPERIMENTS
A. Experiment Setup
1) Dataset: We evaluate the proposed method on the Ima-
geNet compatible dataset [8], [22] as in previous works [46],
[49], [60]. This dataset is used in NIPS 2017 adversarial
competition, including 1000 images.
2) Baseline Attacks: For normally trained models, we
contrast our approach with various cutting-edge assault tech-
niques, including well-known gradient-based methods, MIM
[9], VMI [42], S2I-FGSM [28], transformation-based methods,
DIM [52], Admix [43], PAM [58], PGN [14] feature-based
methods, NRDM [32], FDA [11], FIA [46], RPA [63], NAA
[60]. For defense models, we compare excellent defense-
eﬀective methods, TIM [10], PIM [12]. In addition, we
compare variants of the methods, such as PD as a combined
method of PIM and DIM.
3) Models: We have subjected our method to validation
across a range of models, encompassing both undefended
and adversarially fortiﬁed architectures. The undefended group
consists of Inception-v3 (Inc-v3) [38], Inception-v4 (Inc-v4)
[37], InceptionResNet-v2 (IncRes-v2), ResNet-V1-50 (Res-
50) [20], ResNet-V1-152 (Res-152), and Vgg-16 [36] and 19.
Meanwhile, the fortiﬁed variants, developed through adversar-
ial training [22], [40], encompass Adv-Inc-v3, Adv-IncRes-v2,
Ens3-Inc-v3, Ens4-Inc-v3, and Ens-IncRes-v2. In our exper-
imentation, Vgg-16, Inc-v3, and Res-152 are chosen as the
source models from which we launched attacks against the
rest of the models. To fully evaluate the eﬀectiveness of
the attack against defensive models, we additionally use nine
other advanced defensive models in the evaluations, including
the top-3 models in the NIPS 2017 competition (HGD [24],
R&P [51], and NIPS-r3), two advanced input transformation-
based defensive models, JPEG [18] and FD [27], one certiﬁed
defensive model RS [7].
4) Implementation Details: Parameter conﬁguration is
established in the following manner: A perturbation allowance
of ϵ is set at 16, with an iteration cap of T at 10, resulting
in a step increment α = ϵ/T. The weights for LAG and
general momentum are both ﬁxed at λ = 1 and µ = 1,
respectively. Regarding the stochastic transformation of S, we
adopt a random pixel elimination akin to the one used in FIA
as detailed by Wang et al. [46], assigning a pixel omission
likelihood of p = 0.2. Adhering to the protocols proposed by
Gao et al. [12], values for PIM are stipulated at β = 10 and
γ = 16, and for PIDIM, β = 2.5 with γ = 2, while the kernel
dimension kw for the projection is uniformly ﬁxed at 3 for both
techniques. For attacked layer, Conv 4a is chosen for Inc-v3,
Vgg-16 utilizes Conv3 3, and for Res-152, the terminal layer
of the second block is elected.
B. Results
1) Attacking Normally Trained Models: Table I shows
the performance of the attack on normally trained mod-
els, and our method outperforms other methods on all
models. Speciﬁcally, the attack performance of our method
using Vgg-16, Vgg-19, Inc-v3 and Res-152, and are 98.4%,
97.7%, 87.2%, and 95.6% on average over all target mod-
els. In particular, our approach achieves the highest attack
eﬀectiveness when using Vgg-16 as the source model. In
addition, We also evaluate all feature-based attacks in com-
bination with input transformation-based attacks, e.g., PD
is the combination of PIM and DIM, MFAA+PD is the
combination of MFAA and PD. Experiments demonstrate a
further improvement in the attack capability of our method
MFAA+PD.
Notably, there is a signiﬁcant eﬀect on the transferability
of adversarial examples when diﬀerent networks are used as
source models. We believe that the network’s convolution way
and depth are the two main reasons for this. The convolution
layers of Vgg all use 3 × 3 convolution kernels, and the
number of feature maps (number of channels) is increased
by the convolution operation at each layer. This results in a
regulated structure and rich features. When the LAG fuses the
feature gradients forward through Eq. 5, important features at
diﬀerent scales are greatly enhanced while canceling out the
minor ones. As for the Inception network, the core idea of
the Inception module is to use multiple convolution kernels
of diﬀerent sizes (e.g., 1 × 1, 3 × 3, 5 × 5, etc.) in parallel
along with pooling operations, and then splice their outputs
together to form a multi-channel output. Its extensive use of
1 × 1 convolution reduces the dimensionality of the feature
map, which leaves the fusion of feature gradients without
enough information to achieve reinforcement and oﬀset. Also
there are a large number of convolutions of varying depths
in the Inception structure, and small convolutions with sparse
features can disperse the gradient ﬂow and thus the fusion
capability. To the best of our knowledge, there has been
recent research demonstrating that ResNet-like networks also
cause the gradient ﬂow against an attack to be dispersed [45],
which is why attacks on Res-152 are not as good as those on
Vgg-16.
Secondly, the depth design of Vgg by stacking identical
convolutional kernels makes it highly capable of feature learn-
ing. This design allows the LAG to have enough ﬁne-grained
features to neutralize less important feature gradients, while
the Inception network protects this well. Naturally, this gives
rise to considerations of model robustness. We recommend that
network designers 1) enhance the model to extract features at
Authorized licensed use limited to: Chang'an University. Downloaded on April 23,2026 at 08:34:11 UTC from IEEE Xplore.  Restrictions apply.
ZHENG et al.: ENHANCING THE TRANSFERABILITY OF ADVERSARIAL ATTACKS VIA MULTI-FEATURE ATTENTION 1469
TABLE I
ATTACK SUCCESS RATE OF THE NORMALLY TRAINED MODELS. THE SOURCE MODELS ARE VGG-16, VGG-19, INC-V3, AND RES-152. THE FIRST ROW
IS THE TEST MODEL. “*” DENOTES WHITE-BOX ATTACKS. MFAA IS OUR METHOD. THE COMBINED FEATURE-BASED APPROACH IS DENOTED
AS “***+PD”, E.G. MFAA+PD FOR MFAA COMBINED WITH PIM AND DIM
diﬀerent scales rather than focusing on feature levels, and 2)
use disﬂuent network structures to confuse the gradient ﬂow
needed for adversarial attacks. Multi-scale feature extraction
can greatly reduce the risk of a model being attacked by
features while reducing the parameters. The protection of
complex networks against adversarial gradients is not only
geared towards feature-based, but all attacks that exploit the
ﬂow of model gradients.
2) Attacking Defense Models: Defense models, trained
through adversarial processes, exhibit enhanced robustness
against adversarial examples. As shown in Table II, MFAA still
shows better results than other methods. Our method continues
to outperform others in achieving superior attack eﬃcacy,
which are 94.1%, 92.8%, 49.1%, and 77.9%, improved by
5.6%, 3.3% 5.1%, and 2.9%, on average compared to FIA.
Notably, when using Vgg-16 as the source model, our method
Authorized licensed use limited to: Chang'an University. Downloaded on April 23,2026 at 08:34:11 UTC from IEEE Xplore.  Restrictions apply.
1470 IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY, VOL. 20, 2025
TABLE II
ATTACK SUCCESS RATE OF THE ADVERSARIALLY TRAINED MODELS
Authorized licensed use limited to: Chang'an University. Downloaded on April 23,2026 at 08:34:11 UTC from IEEE Xplore.  Restrictions apply.
ZHENG et al.: ENHANCING THE TRANSFERABILITY OF ADVERSARIAL ATTACKS VIA MULTI-FEATURE ATTENTION 1471
TABLE III
SUCCESS RATE OF COMBINED ATTACKS AGAINST DEFENSIVE METHODS
TABLE IV
ATTACK SUCCESS RATE OF THE DEFENSE MODEL WHEN ATTACKED BY
AN ENSEMBLE ATTACK CONSISTING OF RES-50, RES-152, VGG-16,
AND VGG-19. THE TARGET MODELS ARE FIVE DEFENSE MODELS
achieves an average attack success rate of 94.1% on the
adversarially trained model. We also compare the eﬀect of
the combined approach on the adversarially trained model,
MFAA is still better. In addition to the adversarially trained
models, we test our approach on other advanced defense
models. Table III shows that the average attack success
rate of our method increases from 56.7% to 62.8%. The
experimental results clearly demonstrate which state-of-the-
art input-transformation-based and gradient-based approaches
can substantially outperform in terms of adversarial training
models. We believe that this phenomenon stems from the
mechanism of destroying the intrinsic features, so how to
extract the features inherent to the image rather than model-
dependent is a key direction to break through the defense
models.
Feature-based approaches can naturally integrate multiple
source models to improve transferability. we use Res-50,
Res-152, Vgg-16, and Vgg-19 as source models for ensem-
ble training [26]. Our optimization objective becomes the
sum of the EA of the four source models. As shown in
Table IV, where our method improved performance from
89.6% to 95.1%.
3) Eﬀectiveness of Feature Disruptions: The proposed LAG
contains a gradient between the current layer and deeper layers
in terms of correct categories, which oﬀsets inaccuracies in
feature characterization and strengthens the accuracy of feature
characterization. To demonstrate the accuracy of LAG for
category perception and the eﬀectiveness of the attack on the
destruction of intermediate features. We visualized the deep
features of the image after the attack using feature inversion.
In Figure 5, our attack makes the deep features severely
TABLE V
ALL METRICS ARE MEAN VALUES OF 1000 RANDOMLY SELECTED
IMAGES. OLNR AND NLOR ARE THE MEANS OF ALL 12 MODELS.
COSINE DIST AND NRT DIST IS COMPUTED AT THE
ATTACKED LAYER
corrupted. To quantify feature corruption, we measured the
cosine distance and Normalized Rank Transformation (NRT)
distance of the features before and after the attack in table V.
The proposed attack got the maximum distance. For the degree
of label change, it is intuitively clear that the more severely the
feature is corrupted, the more prominent the label change will
be. Table V reports OLNR and NLOR, the proposed attacks
are much higher than the other methods, demonstrating that
our attacks make the category bias larger. Fig. 1 visualizes how
the model is distracted by the attack. We quantitatively report
in table V the ratio of intersection area and concatenation
area (Intersection over Union, IoU) of the attentional heat map
(grad-CAM [35]) before and after the attack. A smaller IoU
indicates a greater distraction.
4) Eﬀect of Layer-Aggregation Gradient Weight: Figure 7
shows the eﬀect of diﬀerent LAG weight λ, which illustrates
the eﬀect of using diﬀerent λ to attack. It is apparent from
the data that the curve for various source models exhibits a
consistent pattern: as the weight escalates, the mean attack
success rate initially rises but subsequently declines once the
weight becomes excessively large. Across all models, selecting
a weight within the interval [0.5, 1.0] is deemed most eﬀective.
5) Eﬀect of Attacking Various Layers: Choosing various
intermediate layers as attacking layers can give diﬀerent
results. We choose Inc-v3, Vgg-16, Vgg-19 and Res-152
as source models. From shallow to deep layers, we choose
Conv 2b, Conv 4a, Mixed5b, Mixed6a, Mixed7a of Inc-v3,
Conv1 2, Conv2 2, Conv3 3, Conv4 3, Conv5 3 of Vgg-
16 and Conv1 2, Conv2 2, Conv3 4, Conv4 4, Conv5 4
of Vgg-19 as attack layers. For Res-152, We select unit 3 of
the ﬁrst block (B1 u3), unit 7 of the second block (B2 u7),
unit 9 of the third block (B3 u9), unit 19 of the third block
(B3 u19), and unit 29 of the third block (B3 u29). Figure 6
shows the eﬀect of attacking various layers. Resnet-152 and
Inception-v3 are similar in that the attack becomes more and
more eﬀective as the LAG accumulates from deep to shallow
Authorized licensed use limited to: Chang'an University. Downloaded on April 23,2026 at 08:34:11 UTC from IEEE Xplore.  Restrictions apply.
1472 IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY, VOL. 20, 2025
Fig. 5. Feature Inversion: Layer-by-layer Feature Inversion of clean, FDA-adversarial, FIA-adversarial, and MFAA-adversarial examples. The model for
feature inversion is Vgg-16.
Fig. 6. Eﬀect of selecting diﬀerent attack layers. The source models are Vgg-16, Inc-v3 and Res-152. The target models are all the test models.
layers, which ﬁts the principle of LAG. For Vgg-16, the attack
on the intermediate layer is more eﬀective due to the limitation
of the dimension of the shallow features.
C. Ablation Study
The essence of the proposed MFAA lies in the LAG, which
markedly enhances transferability, as evidenced by the results
presented above. To underscore LAG’s impact, we perform an
ablation study assessing the performance diﬀerential between
objectives incorporating LAG and those devoid of it. We
construct four objective functions where L1 optimizes the
feature divergence without constraints like Eq. (5),
L2 =
X
∆clean ⊙ Fi(x) (11)
uses non-aggregate gradient, which obtains the gradi-
ents directly from the original clean image as a feature
Authorized licensed use limited to: Chang'an University. Downloaded on April 23,2026 at 08:34:11 UTC from IEEE Xplore.  Restrictions apply.
ZHENG et al.: ENHANCING THE TRANSFERABILITY OF ADVERSARIAL ATTACKS VIA MULTI-FEATURE ATTENTION 1473
Fig. 7. The eﬀect of layer-aggregation gradient weight on average attack
success rate. The source models of this experiment are Inc-v3, IncRes-v2, Res-
v1-152 and Vgg-16. The value of λ is varied in increments of 0.5, starting at
0 and continuing up to 4.0. Note the weight λ = 0 denotes without knowledge
of the latter layers.
Fig. 8. Eﬀect of LAG on attack success rate. L1 does not use importance
guidance to optimize feature interference, L2 uses raw gradient, L3 adopts
aggregate gradient on transformation inputs, and L4 adopts layer-aggregate
gradient.
guidance map,
L3 =
X
∆aggregate ⊙ Fi(x) (12)
combines several copies that have implemented pixel drop-
ping, with the pixel dropping probability set to the value in
the FIA [46].
L4 =
X
∆la ⊙ Fi(x) (13)
is our proposed loss shown as Eq. (5).
Figure 8 illustrates the eﬀect of the attack for four diﬀerent
feature representations. The proposed L4 overwhelms the other
methods on all models, proving the accuracy of LAG repre-
sentations of category-related features and its eﬀectiveness on
transferability improvement.
```

## 原文图表

![page-11-image-01.png · PDF 第 11 页](assets/page-11-image-01.png)
![page-11-image-02.png · PDF 第 11 页](assets/page-11-image-02.png)
![page-11-image-03.png · PDF 第 11 页](assets/page-11-image-03.png)
![page-11-image-04.png · PDF 第 11 页](assets/page-11-image-04.png)
![page-11-image-05.png · PDF 第 11 页](assets/page-11-image-05.png)

<!-- pdf-extraction:end -->
