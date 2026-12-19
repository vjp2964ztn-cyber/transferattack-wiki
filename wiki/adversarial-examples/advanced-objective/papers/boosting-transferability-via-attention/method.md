---
type: Advanced objective
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-19T13:19:35+00:00'
paper_title: Boosting the Transferability of Adversarial Samples via Attention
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
3. Preliminaries
We represent a DNN image classiﬁer as a function f (x),
which is usually a hierarchical composition of layers of neu-
rons. It outputs the probability vector for a given image x,
where f (x)[i] denotes the probability of the image x be-
longing to class i. We signify the hidden representation of
x in layer k as Ak(x) = fk(x), which consists of multiple
feature maps. We will omit the input x when it is clear from
the context. Therefore, Ac k is the cth feature map in layer
k, and Ac k[m, n] is the output of the neuron with the spatial
position [m, n] therein.
Given a model f , an adversarial counterpart x′ of the
clean image x with ground truth label t should satisfy the
following two conditions:
argmax f (x′) ⁄= t, (1)
and
||x′ − x||p ≤ ǫ. (2)
The ﬁrst condition formulates the attack object, namely,
misleading the target model to a wrong prediction with the
malicious instance x′. The second condition ensures that
1163
the induced distortion to the original image x is impercep-
tible, since ǫ is usually a fairly small number. We adopt l∞
norm in this work, as it is the most widely advocated in the
community [9]. We also note that our method is generally
applicable to other norm choices.
Let l(f (x), t) signify the loss function to guide the train-
ing of model f . Attackers can harness the training loss
function as a surrogate for the attack object in Eq. (1) and
formulate the generation of an adversarial image x′ as the
optimization problem below:
maximize l(f (x′), t),
subject to ||x′ − x||p ≤ ǫ. (3)
4. Method
Under the setup of transfer-based black-box attacks, at-
tackers can only exploit off-the-shelf local models to man-
ufacture deceptive samples. However, the solution to the
above optimization problem of Eq. (3) usually exhibits lim-
ited transferability due to overﬁtting to the source model.
To overcome the pitfall, we propose to augment the
vanilla training loss function with an attention-based reg-
ularization term in Eq. (3). It encourages the search toward
harmful directions common to different deep architectures
when updating the deceptive perturbations.
As illustrated in Figure 2, we will ﬁrst approximate
model attention over extracted features with correspond-
ing back-propagated gradients (Section 4.1). Then we for-
mulate the destruction of attention-weighed combinations
of feature maps as a regularization term to Eq. (3) (Sec-
tion 4.3). Finally, we explain the algorithm we employ to
solve the reformulated optimization problem for adversar-
ial sample generation (Section 4.4).
4.1. Attention Extraction
We suppose that transfer-based attackers can beneﬁt
from explicitly attacking hidden feature detectors within
DNN image classiﬁers. Different from traditional image
classiﬁcation approaches that count on hand-designed fea-
tures, deep learning-based image classiﬁers are renowned
for their competence to automatically extract discriminative
features from images [15]. We can thus separate a DNN im-
age classiﬁer into two parts: a hierarchical feature extrac-
tion module and a softmax classiﬁer. The learned feature
extractors of a DNN image classiﬁer are often so generic
that they can adapt to different domains and tasks [31]. In-
spired by the fact, we expect that lots of feature descrip-
tors are shared among different architectures for the same
task, for example, the edge detector for face recognition.
Therefore, if the synthesized adversarial noise can not only
fool the ﬁnal prediction of a target model, but also severely
contaminate the extracted intermediate features, it is more
likely to transfer across different models.
However, polluting the intermediate features under a re-
stricted perturbation budget may still suffer from overﬁtting
to a speciﬁc model, since there are some feature ﬁlters ex-
clusive to the source model. To address the issue, we ask
the deceptive noise to focus on undermining critical features
for the model prediction. We assume that although different
models may seek for distinct feature evidence to arrive at
the ﬁnal decision, the most crucial features one model pays
attention to are frequently shared among various architec-
tures. For example, for a cat image, it is very likely that
different models all need to exploit the face-related features
when making a correct prediction (Figure 1).
Consequently, we need to derive the importance of di-
verse features to model decisions, namely, the model’s at-
tention. We regard one whole feature map as basis fea-
ture detectors. Therefore, we approximate the importance
of feature map Ac k (i.e., the c-th feature map in layer k) to
class t with spatially pooled gradients:
αc k[t] = 1 Z ∑ m ∑ n ∂f (x)[t] ∂Ac k[m, n] . (4)
Here Z is a normalizing constant such that αc k[i] ∈ [−1, 1].
We name αk[t] the attention weight of the model to various
features extracted in layer k regarding class t.
4.2. Attention Visualization
Built upon the deduced attention weights, we propose
to visualize the attention maps of various models with the
technique of [30]. Such visualization aims to explore what
the model attention looks like and examine whether distinct
models showcase similar attentions for the same correctly
classiﬁed image. Therefore, it serves as a proof of concept
for our idea.
Speciﬁcally, we ﬁrst scale different feature maps with
corresponding model attention weights αc k[t]. Then we per-
form channel-wise summation of all feature maps in the
same layer. After that, we proceed with a ReLU operation
to derive the attention map for the label prediction t:
H t k = ReLU( ∑
c
αc k[t] · Ac k). (5)
We apply the ReLU operation here to remove negative
pixels in the attention map so that we can focus on support-
ive features, which have a positive inﬂuence on the class of
interest. Negative pixels probably stands for features from
other classes. We note that H t k is of the same spatial reso-
lution as the feature maps in layer k. Since the size of the
feature maps varies across different layers and models, we
ﬁnally bilinearly interpolate the attention map to the same
resolution as the input image for better comparison.
For the same cat image, Figure 1 displays the attention
heatmaps of various ImageNet classiﬁers regarding the cat
1164
prediction. We note that all these models correctly classify
the cat image. It corroborates our assumption that diverse
models exhibit similar attention when making a correct pre-
diction.
4.3. Critical Feature Destruction
After obtaining the model attention, we can now ask the
adversarial samples to not only mislead the ﬁnal decision
of the target model, but also destroy the vital intermediate
features. We combine both goals as a novel surrogate attack
object function for Eq. (1):
maximize J(x, x′, t, f ),
where J(x, x′, t, f ) = l(f (x′), t)+
λ
∑
k
||H t k(x′) − H t k(x)||2. (6)
Here the ﬁrst term in J is the vanilla training loss (i.e.,
the cross-entropy loss), and we maximize it to achieve the
ﬁrst goal. The second term measures the distance between
attention-weighed combinations of original feature outputs
and the corrupted counterparts. It corresponds to preferring
great alterations to features with large attention weight and
thus accounts for the second goal. λ is a tunable weight to
control the regularization effect of the second term.
4.4. Optimization Algorithm
After substituting the proposed attack object function
(Eq. (6)) for that in Eq. (3), we can now reformulate the
manufacture of transferable adversarial samples as the fol-
lowing optimization problem:
maximize J(x, x′, t, f ),
where J(x, x′, t, f ) = l(f (x′), t)+
λ
∑
k
||H t k(x′) − H t k(x)||2,
subject to ||x′ − x||p ≤ ǫ. (7)
Therefore, we can freely apply different backbone opti-
mization algorithms to acquire a solution. For fair com-
parisons, the optimization strategy we apply in this paper is
the same as the white-box benchmark (BIM), which is an
iterative reﬁnement of FGSM.
Concretely speaking, BIM extends FGSM into an itera-
tive procedure with a smaller step size ǫ′ in each run:
x′ k+1 = clipx,ǫ{x′ k + ǫ′ sign( ∂l(f (x′k), t) ∂x )}, (8)
where x′0 = x, and clipx,ǫ{x′} conducts pixel-wise clip-
ping for the resultant image x′. Accordingly, it guarantees
that x′ stays within the l∞ ǫ-neighborhood of the seed im-
age x.
Algorithm 1 Attention-guided Transfer Attack (ATA)
Require: A classiﬁer f , attack object function J (Eq. (6)),
a clean image x, and its ground-truth label t
Require: The perturbation budget ǫ, iteration number K
Ensure: ||x′ − x||∞ ≤ ǫ
1: ǫ′ = ǫ K
2: x′0 = x
3: for k = 0 to K − 1 do
4: x′k+1 = clipx,ǫ{x′k + ǫ′ sign( ∂J(x, x′k, t, f ) ∂x )}
5: end for
6: return x′ = x′K
Algorithm 1 summarizes our algorithm to craft transfer-
able adversarial samples. In short, it features an introduc-
tion of attention-based regularization term to the optimiza-
tion procedure of BIM.
```

<!-- pdf-extraction:end -->
