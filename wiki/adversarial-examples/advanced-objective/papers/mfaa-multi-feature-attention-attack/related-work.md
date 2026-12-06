---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T08:11:05+00:00'
paper_title: Enhancing the Transferability of Adversarial Attacks via Multi-Feature Attention
section: related-work
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
II. RELATED WORK
A. White-Box Attacks
With complete information about the target model, the
attacker can use the gradient information about the correct
category to add perturbations to achieve misleading the model.
Fast gradient sign method (FGSM) [15] generates adversarial
examples with one-step gradient updates. Based on the FGSM,
I-FGSM [22] and PGD [29] obtain adversarial examples
by iteratively adding ﬁner perturbations. Carlini and Wagner
Attack (C&W) [5] is an optimization-based attack combining
high attack accuracy and low adversarial perturbation. Adver-
sarial attacks have had great success so far in a white-box
setting. However, white-box attack methods do not work due
to the diﬃculty of obtaining the structure and parameters of
the target model in the real world.
B. Black-Box Attacks
Black-box attacks are usually categorized into query-based
attacks that require access to the model and transfer-based
attacks that use adversarial samples generated in the source
model to successfully attack other models. Query-based black-
box attacks estimate the susceptibility direction of the target
model by the speciﬁc output of a given input [6]. Alternatively,
the attacker trains a surrogate model locally to approximate the
loss gradient of the target model and goes on to successfully
attack the target model by attacking the surrogate model [23],
[34], [44], [59]. Since models in real-world tend to limit
the number of accesses and query-based attacks may cause
suspicion of the target model, transfer-based attacks are more
practical.
C. Transfer-Based Attacks
Transfer-based attacks exploit the fact that the adversarial
examples are transferable between diﬀerent models of the
same task, i.e., the generation of adversarial examples on
the source model (white-box) can mislead the target model
(black-box) [26], [47]. The well-known white-box attacks
tend to greedily add perturbations based on the knowledge
of the target model, which can lead to overﬁtting of the target
function on the source model and result in poor transfer-
ability. Many recent studies have attempted to improve the
transferability of adversarial examples. Some studies mitigate
overﬁtting by advanced gradients, such as MIM [9] and SI-
NI-FGSM [25] use momentum and accelerated gradients to
update the gradient in each iteration, LinBP [19] enhances
transferability by improving the linearity of DNNs in an
appropriate manner, SGM [48] generates highly transferable
adversarial examples using skipped connections. Some studies
perform transformations on the input, such as the diversity
input method (DIM) [52], the translation invariant method
(TIM) [10], and the scale-invariant method (SIM) [25].
The methods based on advanced gradient and input transfor-
mations have achieved excellent results for attacks on models
without defenses. However, in the real world usually come
with defense mechanisms, such as adversarial training [22].
The feature-level approach goes back to the original input
data and tries to destroy intermediate features to obtain trans-
ferability between models, which allows adversarial examples
to work against the defense model. Transferable adversarial
perturbation (TAP) [64] ﬁrst demonstrated that maximizing the
feature distance between a natural image and its adversarial
examples in an intermediate layer can improve transferability.
ILA [21] improves transferability by increasing its perturbation
of the pre-selected layers of the source model. FDA [11] dis-
rupts the features of each layer of the network to achieve high
transferability. The work of [46] proposed a feature importance
awareness attack (FIA) by adding feature importance-aware
base on FDA.
D. Feature Inversion
Feature Inversion refers to the inverse generation of images
or data similar to an input sample from a given feature repre-
sentation of the input. It can be regarded as an inverse mapping
from a low-dimensional feature space to a high-dimensional
data space. Feature inversion analyzes the visual information
in the representation, which maximally reconstructs the image
itself based on its coding. For DNNs, feature inversion can
visually reveal the information represented by each layer.
Mahendran and Vedaldi [30] proposed a general method to
invert representations.
E. Feature-Based Tasks
In the past decades, some mainstream feature descriptors
have been widely used, e.g., SIFT, HOG [1], [2]. With the rise
of deep learning, deep neural networks become powerful fea-
ture extractors. With end-to-end training, deep-learning feature
extractors can learn high-level abstract features from raw data.
Some tasks such as image-retrieval [4], style-transfer [13], and
captioning [54] rely on DNNs to extract deep features.
F. NLOR and OLNR
Evaluating an attack solely in terms of its success rate, i.e.,
fool rate is one-sided. We need some metrics to measure the
level of feature destruction. Ganeshan et al. [11] propose two
new evaluation metrics, New Label Old Rank (NLOR) and Old
Label New Rank (OLNR). For an image, the softmax of the
C-way classiﬁer outputs the conﬁdence of these C categories.
The scores are sorted in descending order so that the label
with the highest score before the attack is called the old label
and the label with the highest score after the attack is called
Authorized licensed use limited to: Chang'an University. Downloaded on April 23,2026 at 08:34:11 UTC from IEEE Xplore.  Restrictions apply.
ZHENG et al.: ENHANCING THE TRANSFERABILITY OF ADVERSARIAL ATTACKS VIA MULTI-FEATURE ATTENTION 1465
the new label. After the attack, the conﬁdence level of the old
label decreases and a new ranking is obtained. The position
of the old label in the new rank is deﬁned as OLNR (Old
Label’s New Rank). The position of the new label in the old
rank is deﬁned as NLOR (New Label’s Old Rank). If an attack
changes the ranking of the score by more, it is a more powerful
attack.
III. PRELIMINARIES
A. Problem Formulation
Given a classiﬁer F (source model) with parameters θ and
x ∈ X is a benign image with ground-true label ytrue. Our goal
is to craft an adversarial image xadv ∈ X that is capable of
fooling another classiﬁer (target model) F′ with parameters
θ′. The generation of adversarial examples can be formulated
as the following optimization problem,
F′(xadv,θ′) , ytrue, s.t.||x − xadv||p ≤ϵ (1)
where ||·||p denotes lp - norm distance, in this work, we use
the l∞ - norm to restrict the adversarial perturbations, and ϵ is
the maximum upper bound allowed for the perturbation.
B. Analysis
Feature-based adversarial attacks are studied to improve
the transferability of adversarial examples by destroying the
intermediate features of an image. TAP [64] directly expands
the distance between the attacked feature and its original
feature.
L1 =
XˇˇFi(xadv) − Fi(x) ˇˇ, (2)
where Fi(x) denotes the feature of i-th layer. There are some
deﬁciencies with this approach. Firstly, it generates adversar-
ial examples by indiscriminately distorting features without
knowing the inherent features of the objects in the image, and
thus tends to fall into model-speciﬁc local optima. Secondly,
the approach takes the additive sum of feature distances of all
layers as the optimization objective, which lacks the distinction
between the eﬃcacy of diﬀerent layers. In fact, applying
feature destruction to diﬀerent layers can lead to very diﬀerent
results [46]. Some work design feature representation methods
diﬀerentially destroy intermediate features. FIA cancels noisy
features by random transformation and destroys intermediate
features diﬀerentially by using the gradient of the input over
the correct categorical score as the importance estimate.
∆x i = ∂l(x, ytrue) ∂Fi(x) , (3)
where l( ˆA·, ˆA·) denotes the logit to the true label ytrue.
The FDA [11] uses high activation as an approximation of
the features that support the current prediction.
L = −
X
(F+ i (x) − F− i (x)), (4)
where F+ i (x) denotes that activations supporting the current
prediction and F− i (x) denotes unsupported. However, there are
still two serious problems with these methods.
Problem 1: Empirical studies from most DNN-based models
e.g., Inception [38] and ResNet [20], have shown that models
tend to extract object-speciﬁc features (i.e., the attention of
the model) to improve classiﬁcation accuracy. Because of
the diversity of training datasets and network structures,
diﬀerent models extract some exclusive features called model-
speciﬁc features. Improving the transferability of adversarial
examples focus on disrupting the attention of features common
to the models, rather than those model-speciﬁc ones. The
convolutional layers of DNNs are hierarchical, and diﬀerent
convolutional layers have diﬀerent semantic levels [56]. Since
the correct category score is the last layer of the model, it
contains the features with the maximum global and model
relevance. Therefore, the gradient on the correct classiﬁcation
score is used as an importance estimate, which not only
depends on the accuracy of the model but also includes
model-speciﬁc features. This defeats the goal of improving
transferability, which is to spend more eﬀort destroying fea-
tures that are not model-speciﬁc.
Problem 2: The selection of diﬀerent layers as the object
of destruction may achieve completely diﬀerent results [46],
and there is no optimal way to choose an optimal layer so
far. Existing methods select the attacked layer by testing the
eﬀect of multiple layers [46] or by optimizing the objective
function of all layers indiscriminately, such as Eq. (2) and
Eq. (4). The former essentially destroys a single layer of
features. When perturbations are delivered to deeper layers,
they do not accurately interrupt deeper features. This leads to
incomplete destruction of features that support prediction at
diﬀerent depths. The latter has no weight metric for layers.
However, having a limit on the size of the perturbation makes
the attack unfocused, which leads to optimization deviating
from the transferable direction.
To address these issues, we expect to ﬁnd a mechanism
to guide feature destruction. It contains weighting metrics for
diﬀerent features at diﬀerent and the same layers, while avoid-
ing over-reliance on the source model’s category scores. We
construct LAG and EA to fuse deep features to shallow ones,
oﬀsetting object-irrelevant features and strengthening object-
relevant features, allowing the attack to focus on destroying
key features. Figure 2 outlines the proposed attack (MFAA),
where the LAG can eﬀectively synthesize a deeper perception
of feature importance, and the EA, as the object of optimiza-
tion, represents the contribution of features of the attacked
layer to the correct category. Finally, EA guides the algorithm
to destroy object-related features, i.e., reduce features with
positive weights and increase features with negative weights.
```

<!-- pdf-extraction:end -->
