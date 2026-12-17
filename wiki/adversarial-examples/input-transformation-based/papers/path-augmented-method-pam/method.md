---
type: Input transformation-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Samples by Path-Augmented Method
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2303.15735v1
  title: Improving the Transferability of Adversarial Samples by Path-Augmented Method
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
3. Method
In this section, we ﬁrst describe the state-of-the-art
augmentation-based attacks (SIM and Admix). Then we an-
alyze the limitation of such approaches. We ﬁnally present
our Path-Augmented Method (PAM) to overcome the pit-
falls of such attacks.
3
3.1. Augmentation-based Attacks
We ﬁrst set up some notations. We denote the benign in-
put image as x and the corresponding true label as y. We
represent the output of a DNN classiﬁer by f(x). J(x,y)
stands for the classiﬁcation loss function of the classiﬁer,
which is usually the cross-entropy loss. Given the target
image x, adversarial attacks aim to ﬁnd an adversarial sam-
ple xadv, which can mislead the classiﬁer, i.e., f(xadv) ⁄=
f(x), while it is human-imperceptible, i.e., satisfying the
constraint
‖‖x−xadv‖‖ p < ϵ. ‖·‖p represents the Lp norm,
and we focus on the L∞ norm here to align with previous
papers [9, 20].
Prevailing white-box attacks like FGSM [11] usually
craft adversarial samples by solving the following con-
strained maximization problem:
max
xadv
J(xadv,y) s.t. ‖‖x−xadv‖‖ ∞ <ϵ.
Scale Invariant Method (SIM) ﬁrst computes the aver-
age gradient ¯g of the classiﬁcation loss with respect to m
scaled copies of the target image. Then it updates the target
image with the sign of ¯g by a small step size ϵ′ = ϵ T in each
iteration, where T is the iteration number. The update rule
is formulated below:
¯gt+1 = 1 m
m−1∑
i=0
∇xadv t J( 1 2i ·xadv t ,y),
xadv t+1 = xadv t + ϵ′·sgn{¯gt+1}.
(1)
Admix ﬁrst replaces the target image with m2 mixtures
of the target image and the images from other categories
(x′∈X′). Then it follows SIM by using m1 scale copies of
the mixed images. Therefore, Admix computes the update
gradient as follows:
¯gt+1 =
1
m1 ·m2
∑
x′ ∈X ′
m1 −1∑
i=0
∇xadv t J( 1 2i · (xadv t + η· (x′)),y),
where η is the strength of x′ in the mixture image.
3.2. Analysis
After pre-processing, the pixel value of an image will
be normalized. We denote the image with pixel values all
equal to 0 as the origin 0 in the normalized space. We note
that the origin is a pure color image, since all its pixels have
constant RGB values when we transform the origin in the
normalized space back to the original color space.
We ﬁnd that when generating adversarial samples, SIM
and Admix actually augment images from a linear path.
Speciﬁcally, SIM augments multiple scaled copies of the
target image: 1 2i ·xadv t = 1 2i ·xadv t + (1 − 1 2i ) · 0, which
is a linear combination of the target image and the ori-
gin. Therefore, SIM exponentially augments images along
a linear path from the target image to the origin. Admix
ﬁrst replaces the target image with the mixture of the tar-
get image and the image from other categories (x′ ∈ X′):
xadv t + η ·x′. Then it follows SIM to augment multiple
scaled copies of the mixture image: 1 2i · (xadv t + η·x′) = 1
2i ·(xadv t +η·x′)+(1− 1 2i )·0, which is also a linear combi-
nation of the mixed target image and the origin. Therefore,
Admix exponentially augments images along a linear path
from the mixed target image to the origin.
From the above analysis, we argue that SIM and Ad-
mix suffer from two pitfalls. The ﬁrst one is the limited
augmentation path. SIM and Admix only consider the aug-
mentation path to one baseline image, which is the origin.
However, there are other possible augmentation paths that
can increase the diversity of the augmented images. There-
fore, the limited diversity of the augmented images can in-
cur limited transferability of the resultant adversarial sam-
ple. Besides, the augmentation path of SIM and Admix may
be overlong. They may augment images that are too far
away from the target image. As a result, the augmented im-
ages are close to the origin, which contains no information
about the target image. Augmenting such images can dis-
tract the learning of adversarial samples against the target
image, thus harming adversarial transferability.
3.3. Path-Augmented Method
To overcome the pitfalls of state-of-the-art
augmentation-based attacks, we propose the Path-
Augmented Method (PAM). We ﬁrst describe how we
explore more augmentation paths to increase the diversity
of augmented images. Then we introduce our method to
constrain the length of the augmentation path to make the
augmented images preserve the semantic meanings of the
target image.
3.3.1 Augmentation Path Exploration
In order to diversify the augmented images, we propose to
explore more augmentation paths. In fact, the augmentation
paths starting from the target image are numerous, consid-
ering the continuous image space. In order to deal with the
efﬁciency problem, we ﬁrst construct a candidate augmen-
tation path pool by selecting representative augmentation
paths. Then, we employ the augmentation path candidate in
a greedy manner when crafting adversarial samples.
We ﬁrst demonstrate the construction of the candidate
augmentation path pool. To reduce the numerous searching
space and align with SIM, we only consider the pure color
images as the baseline image for the augmentation path.
4
Moreover, we select distinct baseline images to guarantee
the augmented images on the paths are diverse. The close
augmented images have similar augmented gradients hav-
ing similar effects on transferability. Therefore, we divide
the whole image space into multiple regions and select one
baseline from each region as the representative augmenta-
tion path to form a candidate augmentation path pool. In
general, we regard the image space is normalized to [-1,
1] for the RGB channel. We divide each channel by three
points (-1, 0, 1) to largely diversify the path, so we have
33 = 27 representative augmentation paths for the image
space. Although we can divide each channel more precisely,
the number of augmentation paths increase in cubic degree.
Therefore, our way of constructing the augmentation path
pool is efﬁcient in improving the transferability.
Afterward, we discuss how to utilize the constructed
augmentation path pool for generating adversarial samples.
Intuitively, we combine more augmentation paths to com-
pute the gradient, the higher transferability we can obtain,
but the computation complexity will increase. Thus, we
should balance the transferability and the computation com-
plexity. In consequence, the number of augmentation paths
n we select is a hyperparameter to tune. After the determi-
nation of the augmentation paths number for computing the
gradient, we should also ﬁgure out the augmentation paths
we select from the candidate augmentation path pool. We
ﬁrst rank the augmentation paths in the candidate path pool
by deploying the following adversarial attack and measur-
ing the average transferability on a development dataset to
rank each augmentation path. For simplicity, we denote
the baseline image from the path pool as x′. Therefore
the i-th scaled augmented image along the path from the
target image x to the baseline image x′ is represented by
1
2i ·x + (1 − 1 2i ) ·x′.
¯gt+1 = 1 m
m−1∑
i=0
∇xadv t J( 1 2i ·xadv t + (1 − 1 2i ) ·x′,y)
We follow a greedy manner in that we choose the top-
n augmentation paths and directly combine the gradient of
augmented images from those augmentation paths together
for generating adversarial samples.
3.3.2 Semantics Preservation
In order to keep the semantics of the augmented images on
the augmentation paths consistent with the target image, we
can constrain the length of the augmentation path and aug-
ment the images in the semantics-consistent part to avoid
the overlong path. However, it is hard to directly know
the semantics-consistent part of the augmentation path. We
can use the prediction of the classiﬁer on the image along
the augmentation path to identify the semantics-consistent
length. If the augmented image is semantics-consistent, the
augmented image should have the same prediction as the
target image. Therefore, the semantics-consistent length is
actually to ﬁnd the decision boundary of the target image
class along the augmentation path. Thus, we train a Seman-
tics Predictor (SP) to constrain the length of each augmen-
tation path. The SP takes the image as the input and predicts
the semantic ratio on each augmentation path. The seman-
tic ratio is represented by a scaling factor r∈ [0, 1] on each
augmentation path. Therefore, we can utilize the semantic
ratio to constrain the length of the augmentation path. We
augment the gradient in the semantics-consistent length to
obtain meaningful gradients. Therefore, the i-th scaled im-
age along the augmentation path from the target image x
to the baseline image x′ with a semantic scaling factor r is
represented by 1 2i ·x + (1 − 1 2i )r·x′.
The Semantics Predictor (SP) is a lightweight neural net-
work consisting of ﬁve layers: two Convolutional layers,
two Average Pooling layers, and one Fully Connected layer.
The image is fed into one Convolutional layer with a kernel
size of 5 × 5 and one Average Pooling layer with a stride
of 4, which can largely reduce the dimension. Then the fea-
ture map is sent into another Convolutional layer and Av-
erage Pooling layer with the same setting. After that, the
feature map is fed into a Fully Connected layer with Sig-
moid activation, and the output size is set to be the number
of augmentation paths. The output of the lightweight neu-
ral network is exactly the semantic scaling factor of each
augmentation path. The training objective is to minimize
the difference between the conﬁdence score of the true la-
bel and the highest conﬁdence score from other classes, as
shown below. We train the Semantics Predictor with Adam
optimizer for ﬁfteen epochs and set the learning rate to be
1 × 10−4.
xb = SP (x) ·x′ + (1 −SP (x)) ·x
loss =
‖‖‖‖F (xb,y) − max y′⁄=y F (xb,y′) ‖‖‖‖ 2
3.3.3 Attacking Equation and Comparison
The attacking equation of PAM is shown below, where x′ j
is the baseline image of j-th augmentation path in the aug-
mentation path pool, and rj is the semantic ratio of j-th aug-
mentation path from the Semantic Predictor. n is the num-
ber of augmentation paths, and m is the number of copies.
xi,j t = 1 2i ·xadv t + (1 − 1 2i )rj ·x′ j
¯gt+1 = 1 m·n
n−1∑
j=0
m−1∑
i=0
∇xadv t J(xi,j t ,y)
5
Finally, we regard the current state-of-the-art methods
SIM [20], and Admix [35] are special cases of the PAM be-
cause both SIM and Admix treat the origin as the baseline
and augment the gradient along a linear path. SIM utilizes
the target image as the starting point, but Admixs select
mixtures of the target image with images from other classes
as starting points. Our PAM tries to solve two problems of
the previous methods: the limited and overlong augmenta-
tion path. We ﬁrst augment images from multiple augmen-
tation paths to explore other augmentation directions. Be-
sides, we train a lightweight neural network Semantic Pre-
dictor to constrain the length of each augmentation path for
providing a semantics-consistent gradient.
```

<!-- pdf-extraction:end -->
