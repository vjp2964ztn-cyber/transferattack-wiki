---
type: Input transformation-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Transferable Adversarial Examples with Bayesian Approach
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2208.06538v2
  title: Transferable Adversarial Examples with Bayesian Approach
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
3 The Proposed Attack: BayAtk
In this section, we develop BayAtk, which is outlined in Algorithm 1
and Figure 1.
3.1 Motivation
The generation of adversarial examples can be formulated as an
optimization task that shares similarities with the training process of
DNNs. The essence of training a DNN lies in identifying a suitable
set of parameters that enables the model’s high performance on both
seen and unseen data. The primary goal of transfer-based attacks
is to produce adversarial examples that are transferable across a
diverse range of black-box models. Therefore, the transferability of
adversarial examples is naturally akin to the generalization ability
of DNNs. Recognizing this relationship, it is straightforward to
explore model-generalization-promoting techniques to nourish the
transferability of adversarial examples.
To this end, we investigate typical model-generalization-promoting
techniques [1, 31] and summarize them as follows:
• More data. Collecting more data is always a simple yet ef-
fective strategy to improve the model’s generalization. In
the context of adversarial examples, this strategy amounts
to training more models with diverse architectures as the
proxy models, i.e., ensemble attack [20]. However, despite
the simplicity of this strategy, model training is inherently
resource-intensive, not to mention the computational costs in-
volved in training multiple models, especially on large-scale
datasets like ImageNet.
• Robust optimization algorithms. Robust optimization algo-
rithms, like momentum optimization, enjoy the capacity to
prevent convergence into suboptimal local minima. These
algorithms have been extensively examined in existing litera-
ture [6, 18].
• Model regularizations. This strategy involves restricting the
model’s expression ability by imposing specific constraints
or penalties on its parameters, such as 𝐿1 or 𝐿2 regularization.
These regularizations encourage the model to concentrate on
identifying the most discriminative features, thereby mitigat-
ing the risk of overfitting. Furthermore, these regularizations
embody Bayesian approach, wherein each model parame-
ter is assigned a specific prior distribution, reflecting prior
knowledge. For example, the adoption of a Gaussian or Lapla-
cian prior leads to the derivation of 𝐿1 or 𝐿2 regularizations,
respectively.
Drawing upon the above analysis, Bayesian approach can consider-
ably mitigate the overfitting problem and hence enjoys the potential
to promote the cross-model transferability of adversarial examples.
To our best knowledge, there is an absence of research specifically
focused on harnessing Bayesian approach to analyze and boost
the transferability of adversarial examples, leaving a considerable
research gap. To bridge this gap, we seek to leverage Bayesian
approach to study the transferability of adversarial examples.
3.2 Transferable Adversarial Examples with
Bayesian Approach
The adversarial example of 𝑥 can be written as 𝑥adv = 𝑥+𝛿, where
𝛿 is the adversarial perturbation for 𝑥. We formulate the following
optimization task for generating adversarial perturbation 𝛿:
𝛿∗ = arg min
𝛿
𝑝(𝑥+𝛿,𝑦|M), 𝑠.𝑡.,||𝛿||∞≤𝜖, (3)
where 𝑝(𝑥 +𝛿,𝑦|M) represents the joint probability of 𝑥 +𝛿 and
𝑦 given the proxy model M, and 𝜖 is a constant to control the
maximum magnitude of 𝛿, i.e., attack strength. Intuitively, given 𝑥
and 𝑦, Equation 3 aims to identify the most effective 𝛿 that minimizes
the association between 𝑥 +𝛿 and 𝑦. The above optimization task
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY Mingyuan Fan, Cen Chen, Wenmeng Zhou, and Yinggui Wang
Figure 1: The overview of the proposed attack BayAtk. In each iteration, BayAtk samples several instances from the transferability-
promoting priors and feeds them into the proxy model to obtain the model’s prediction probabilities. Then, BayAtk weights these
probabilities using the adaptive dynamic weighting strategy. Finally, BayAtk employs backpropagation algorithm for updates.
Algorithm 1 BayAtk
Input: M: the proxy model; 𝑥,𝑦: the natural sample and its ground-
truth label; 𝜖: perturbation budget; 𝛿: adversarial perturbation; 𝑇 :
the number of iterations; 𝛼: step size; 𝑄: the number of instances
to sample per iteration.
1: Adversarial perturbation 𝛿 is randomly initialized within the
range between −𝜖 and 𝜖.
2: for each iteration 𝑖 = 1 to 𝑇 do
3: Sample 𝑄 instances, denoted as (𝑥+𝛿)⊙𝑚1,...,(𝑥+𝛿)⊙𝑚𝑄
from 𝑝(𝑥+𝛿). ⊲ Use pixel-level removal prior or region-based
soft removal prior.
4: Compute the optimization objective L = 1 𝑄 ˝𝑄 𝑖=1 M((𝑥 +
𝛿)⊙𝑚𝑖)[𝑦]·M((𝑥+𝛿)⊙𝑚𝑖)[𝑦]. ⊲ The
first M((𝑥 +𝛿)⊙𝑚𝑖)[𝑦] serves as weights, i.e., our adaptive
dynamic weighting strategy.
5: Calculate the gradient 𝑔 = ∇𝛿L
6: Update adversarial perturbation 𝛿 = 𝛿−𝛼 sign(𝑔).
7: Clip adversarial perturbation 𝛿 = max(min(𝛿,𝜖),−𝜖). ⊲
max and min are element-wise operations.
8: end for
9: Return: the crafted adversarial example 𝑥+𝛿.
can be rewritten as follows:
𝛿∗ = arg min
𝛿
𝑝(𝑥+𝛿,𝑦|M) = arg min
𝛿
𝑝(𝑥+𝛿,𝑦,M)
𝑝(M)
= arg min
𝛿
𝑝(𝑥+𝛿,𝑦,M)
𝑝(𝑥+𝛿,𝑀)
𝑝(𝑥+𝛿,M)
𝑝(M)
= arg min
𝛿
𝑝(𝑦|𝑥+𝛿,M)𝑝(𝑥+𝛿|M),
𝑠.𝑡.,||𝛿||∞≤𝜖,
(4)
where 𝑝(𝑦|𝑥+𝛿,M) represents the probability that the proxy model
M classifies 𝑥 +𝛿 as belonging to class 𝑦, and 𝑝(𝑥 +𝛿|M) repre-
sents the appearing likelihood of 𝑥+𝛿 under model M. In common
transfer-based attacks [6, 15], 𝑝(𝑥 +𝛿|M) is often set to 1, hence
focusing primarily on the minimization of 𝑝(𝑦|𝑥 +𝛿,M), i.e., the
(a) Original
 (b) ResNet50
 (c) DenseNet121
Figure 2: We divide the leftmost image into different regions
and compute the sensitivity of ResNet50 and DenseNet121 to
the features in these regions (by summing the absolute values of
the gradients). We see that model-specific features learned by
ResNet50 and DenseNet121 (the bright squares) are located in
different positions, one in the upper left corner and the other
in the lower right corner. In contrast, cross-model features are
more concentrated in the central area of the image. If we directly
maximize the loss of the sample on ResNet50, the generated
adversarial example tends to overly focus on disrupting the
features in the upper left corner while neglecting the features in
the central part of the image.
probability of the model classifying 𝑥 +𝛿 as belonging to class 𝑦.
Unfortunately, this often makes resulting adversarial perturbation
𝛿∗, while potentially optimal for the proxy model M, ineffective
when applied to the target model. This reduction in effectiveness is
generally attributed to the overfitting of 𝛿∗ to the proxy model M.
By contrast, Bayesian approach advocates for assigning a specific
distribution to 𝑝(𝑥 +𝛿|M) based on prior knowledge, rather than
treating 𝑝(𝑥+𝛿|M) as a constant. Yet, to our best knowledge, there
remains a research gap in understanding what constitutes an appro-
priate prior for transferable adversarial examples. We first address
this gap, followed by designing our attack.
What constitutes a suitable prior? It is widely shared that DNNs
classify images by extracting and analyzing features within those
images. Accordingly, the effectiveness of adversarial examples is
grounded in the capability of their associated adversarial noises to
Transferable Adversarial Examples with Bayesian Approach Conference acronym ’XX, June 03–05, 2018, Woodstock, NY
corrupt these features. For clarity, we categorize these features as
either cross-model features or model-specific features. Cross-model
features are those that are universally learned by various DNNs,
whereas model-specific features are exclusive to each model. This
distinction suggests that the limited transferability of adversarial
examples can be primarily attributed to their overemphasis on com-
promising model-specific features while neglecting the cross-model
features. In other words, model-specific features offer a shortcut
to fool the proxy model and focusing exclusively on optimizing
the probability 𝑝(𝑦|𝑥+𝛿,M) may excessively exploit this shortcut.
The consequence is the under-emphasis on attacking cross-model
features, resulting in adversarial examples that exhibit less transfer-
ability.
Let us delve deeper into this analysis. We can describe the prob-
ability of the proxy model M identifying 𝑥 as 𝑦 in the following
manner:
𝑝(𝑦|𝑥+𝛿,M) = 𝑀(𝑥)[𝑦] =
∑︁
ℎ𝑖 ∈H
𝑓𝑖(ℎ𝑇 𝑖 𝑥), H = {ℎ𝑖}, (5)
where H represents the collection of features ℎ𝑖 learned by the proxy
model during its training process. The term ℎ𝑇 𝑖 𝑥 quantifies the rele-
vance of each feature ℎ𝑖 to the input image 𝑥. To accommodate the
inherent non-linearity of DNNs, we incorporate a nonlinear trans-
formation denoted by 𝑓𝑖(·). Moreover, 𝑓𝑖 is monotonic, as a stronger
presence of feature ℎ𝑖 in 𝑥 typically amplifies ℎ𝑖’s influence on the
model’s decision-making process. If ℎ𝑖 positively correlated with
class 𝑦, 𝑓𝑖(ℎ𝑇 𝑖 𝑥) raises with increasing ℎ𝑇 𝑖 𝑥. Conversely, if negatively
correlated, the value decreases. In either case, 𝑓𝑖 remains monotonic
in its relationship to ℎ𝑖. Similarly, we can express the target model
G as 𝑝(𝑦|𝑥 +𝛿,G) = G(𝑥)[𝑦] = ˝ ℎ𝑖 ∈H𝑡𝑖(ℎ𝑇 𝑖 𝑥). Without loss of
generality, let ℎ1 be model-specific features learned by the proxy
model, with the remaining features being cross-model. Moreover, for
the sake of discussion, we assume that different features are orthog-
onal and have equal norms1. Since ℎ1 is specific to the proxy model,
ℎ1 can significantly influences the proxy model’s decision-making
but has a small impact on the target model’s predictions. Therefore,
whether or not input data includes ℎ1 should not significantly af-
fect the target model’s predictions, indicating that changes in 𝑡1 are
small, and 𝑡1’s derivative is correspondingly small. Figure 2 provides
a specific example illustrating that ℎ1 does not significantly affect
the target model’s predictions.
Demontis et al. [5] demonstrated that the effectiveness of adver-
sarial examples generated by the proxy model against the target
model positively correlates with the similarity in the gradient direc-
tions of 𝑀(𝑥)[𝑦] and 𝐺(𝑥)[𝑦]. The gradients of the proxy and target
models with respect to input data are given by:
∇𝑥𝑀(𝑥)[𝑦] =
∑︁
ℎ𝑖 ∈H
𝑓′ 𝑖 ℎ𝑖, ∇𝑥𝐺(𝑥)[𝑦] = ∑︁
ℎ𝑖 ∈H
𝑡′ 𝑖ℎ𝑖. (6)
1This assumption holds when we divide an image into multiple regions, treating each
region as a distinct feature. This also serves as one of the reasons for employing the
region-based soft removal prior later on.
The cosine similarity between 𝑓′ 1 ℎ1 and ∇𝑥𝐺(𝑥)[𝑦] is as follows:
sim(𝑓′ 1 ℎ1,∇𝑥𝐺(𝑥)[𝑦]) = (𝑓′ 1 ℎ1)· (˝ ℎ𝑖 ∈H𝑡′ 𝑖ℎ𝑖 ) ∥𝑓′ 1 ℎ1 ∥

˝ ℎ𝑖 ∈H𝑡′ 𝑖ℎ𝑖

=
𝑓′ 1 𝑡′ 1 ∥ℎ1 ∥2
∥𝑓′ 1 ℎ1 ∥

˝ ℎ𝑖 ∈H𝑡′ 𝑖ℎ𝑖

.
(7)
We compute the cosine similarity between ˝ 𝑖≠1 𝑓′ 𝑖 ℎ1 and ∇𝑥𝐺(𝑥)[𝑦]:
sim(
∑︁
𝑖≠1
𝑓′ 𝑖 ℎ𝑖,∇𝑥𝐺(𝑥)[𝑦]) =
(˝
𝑖≠1 𝑓′ 𝑖 ℎ𝑖 ) · (˝ ℎ𝑖 ∈H𝑡′ 𝑖ℎ𝑖 )

˝ 𝑖≠1 𝑓′ 𝑖 ℎ1



˝ ℎ𝑖 ∈H𝑡′ 𝑖ℎ𝑖

=
˝
𝑖≠1 𝑓′ 𝑖 𝑡′ 𝑖∥ℎ𝑖∥2

˝ 𝑖≠1 𝑓′ 𝑖 ℎ𝑖



˝ ℎ𝑖 ∈H𝑡′ 𝑖ℎ𝑖

. (8)
Let us consider the relative size of sim(˝ 𝑖≠1 𝑓′ 𝑖 ℎ𝑖,∇𝑥𝐺(𝑥)[𝑦]) and
sim(𝑓′ 1 ℎ1,∇𝑥𝐺(𝑥)[𝑦]):
sim (˝ 𝑖≠1 𝑓′ 𝑖 ℎ𝑖,∇𝑥𝐺(𝑥)[𝑦])
sim(𝑓′ 1 ℎ1,∇𝑥𝐺(𝑥)[𝑦]) =
˝
𝑖≠1 𝑓′ 𝑖 𝑡′ 𝑖 ||ℎ𝑖 ||2
|| ˝ 𝑖≠1 𝑓′ 𝑖 ℎ𝑖 ||
𝑓′ 1 𝑡′ 1 ||ℎ1 ||2
||𝑓′ 1 ℎ1 ||
=
˝
𝑖≠1 𝑓′ 𝑖 𝑡′ 𝑖˝
𝑖≠1 𝑓𝑖
𝑓1
𝑓1𝑡1
=
˝
𝑖≠1 𝑓𝑖𝑡𝑖 𝑡1˝
𝑖≠1 𝑓𝑖
.
(9)
Because 𝑡𝑖 is significantly smaller than 𝑡1 for 𝑖 ≠ 1, it follows that
sim(˝ 𝑖≠1 𝑓′ 𝑖 ℎ𝑖,∇𝑥𝐺(𝑥)[𝑦]) is greater than sim(𝑓′ 1 ℎ1,∇𝑥𝐺(𝑥)[𝑦]).
Put another way, if a prior can facilitate the disruption of cross-model
features, it can be considered a transferability-enhancing prior. In
light of the above insight, we define transferability-promoting prior
as follows:
Definition 3.1. (Transferability-promoting Prior) A prior is
considered transferability-enhancing if it directs adversarial exam-
ples to solely disrupt cross-model features.
However, due to the black-box nature of the target model and
the complexity of DNNs, identifying the cross-model features is
indeed intractable, which somewhat undermines the applicability
of Definition 3.1. Therefore, we propose an inclusive version of
Definition 3.1:
Definition 3.2. (Transferability-promoting Prior, Relaxed Ver-
sion) A prior is considered transferability-enhancing if it encourages
adversarial examples to corrupt a broader range of features in a more
balanced manner.
In Definition 3.2, the focus shifts from solely targeting cross-
model features to disrupting a wider range of features in a balanced
manner. Intuitively, this also can mitigate the excessive attention on
corrupting model-specific features during the generation of adver-
sarial examples, thereby promoting the transferability of the crafted
adversarial examples. Actually, the intuition of disrupting a broader
range of features has been explored in previous literature [14] and
our contribution lies in formally validating this intuition and provid-
ing an explanation within a Bayesian framework. In the remainder
of this paper, unless explicitly stated otherwise, we adopt Definition
3.2 by default.
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY Mingyuan Fan, Cen Chen, Wenmeng Zhou, and Yinggui Wang
Algorithm 2 BayAtk (Targeted Version)
Input: M: the proxy model; 𝑥,𝑦𝑡 : the natural sample and target
label; 𝜖: perturbation budget; 𝛿: adversarial perturbation; 𝑇 : the
number of iterations; 𝛼: step size; 𝑄: the number of instances to
sample per iteration.
1: Adversarial perturbation 𝛿 is randomly initialized within the
range between −𝜖 and 𝜖.
2: for each iteration 𝑖 = 1 to 𝑇 do
3: Sample 𝑄 instances, denoted as (𝑥+𝛿)⊙𝑚1,...,(𝑥+𝛿)⊙𝑚𝑄
from 𝑝(𝑥+𝛿).
4: Compute the optimization objective L = 1 𝑄 ˝𝑄 𝑖=1 M((𝑥 +
𝛿)⊙𝑚𝑖)[¬𝑦𝑡]·M((𝑥+𝛿)⊙𝑚𝑖)[¬𝑦𝑡].
5: Calculate the gradient 𝑔 = ∇𝛿L
6: Update adversarial perturbation 𝛿 = 𝛿−𝛼 sign(𝑔).
7: Clip adversarial perturbation 𝛿 = max(min(𝛿,𝜖),−𝜖).
8: end for
9: Return: the crafted adversarial example 𝑥+𝛿.
3.3 Pixel-level Removal Prior
We here present a transferability-promoting prior which we term
the pixel-level removal prior. Simply put, the pixel-level removal
prior randomly nullifies a pixel value from 𝑥. Let 𝑥 be of dimension
𝐾. Defined formally, the pixel-level removal prior is expressed as
𝑝(𝑥) = 𝑥 ⊙𝑚𝑙 , where 𝑚𝑙 is a binary vector of the same shape as 𝑥.
In 𝑚𝑙 , all elements are set to 1, except for 𝑙-th element, which is set
to 0. The index 𝑙 is sampled from a categorical distribution over the
set {1, 2,...,𝐾}, with each element having an equal probability of
1
𝐾 of being selected.
The intuition behind the pixel-level removal prior is straightfor-
ward. Applying the pixel-level removal prior to Equation 4 intuitively
makes the generated adversarial examples that are not only threat-
ening to the proxy model but also less sensitive to the removal of a
single-pixel value as well as the features associated with the pixel. In
this way, the pixel-level removal prior could potentially address the
issue of adversarial examples being overly reliant on exploiting spe-
cific features. To substantiate this rationale, we engage in a formal
examination (Theorem 3.3).
THEOREM 3.3. Pixel-level removal prior is a transferability-
promoting prior.
We first restate the minimization of Equation 4 with 𝑝(𝑥+𝛿|M) =
1 as follows:
𝛿∗ = arg min
𝛿
𝑝(𝑦|𝑥+𝛿,M) = arg min
𝛿
∑︁
ℎ𝑖 ∈H
𝑓𝑖(ℎ𝑇 𝑖 (𝑥+𝛿))
𝑠.𝑡.,||𝛿||∞≤𝜖.
(10)
Let us now proceed to the proof of Theorem 3.3. When leveraging the
pixel-level removal prior as 𝑝(𝑥), the optimization of 𝑝(𝑦|𝑥,M)𝑝(𝑥)
translates to:
𝑝(𝑦|𝑥+𝛿,M)𝑝(𝑥+𝛿) = E𝑝(𝑥+𝛿){𝑝(𝑦|𝑥+𝛿,M)}
= 1 𝐾 𝐾∑︁ 𝑙=1 ∑︁ ℎ𝑖 ∈H 𝑓𝑖(ℎ𝑇 𝑖 ((𝑥+𝛿)⊙𝑚𝑙))
= 1 𝐾 𝐾∑︁ 𝑙=1 ∑︁ ℎ𝑖 ∈H 𝑓𝑖(ℎ𝑇 𝑖 (𝑥+𝛿)−ℎ𝑖[𝑙]·(𝑥+𝛿)[𝑙])
= 1 𝐾 𝐾∑︁ 𝑙=1 ∑︁ ℎ𝑖 ∈H 𝑓𝑖(ℎ𝑇 𝑖 (𝑥+𝛿))
− 1 𝐾 𝐾∑︁ 𝑙=1 ∑︁ ℎ𝑖 ∈H1 𝑓′ 𝑖 (ℎ𝑇 𝑖 (𝑥+𝛿))(ℎ𝑖[𝑙]·(𝑥+𝛿)[𝑙])
=
∑︁
ℎ𝑖 ∈H
𝑓𝑖(ℎ𝑇 𝑖 (𝑥+𝛿))
− 1 𝐾 ∑︁ ℎ𝑖 ∈H1 𝑓′ 𝑖 (ℎ𝑇 𝑖 (𝑥+𝛿)) 𝐾∑︁ 𝑙=1 (ℎ𝑖[𝑙]·(𝑥+𝛿)[𝑙])
=
∑︁
ℎ𝑖 ∈H
𝑓𝑖(ℎ𝑇 𝑖 (𝑥+𝛿))− 1 𝐾𝑓′ 𝑖 (ℎ𝑇 𝑖 (𝑥+𝛿))ℎ𝑇 𝑖 (𝑥+𝛿)
𝑠.𝑡.,||𝛿||∞≤𝜖,
(11)
where the operator (𝑥)[𝑖] signifies the extraction of the 𝑖-th element
from the vector 𝑥. The summation regarding 𝑙 averages the effect of
removing each pixel across all positions indexed by 𝑙. The third line
to the fourth line in Equation 11 hires Taylor expansion.
The last row of Equation 11 illustrates that the focal point of opti-
mization becomes more uniformly allocated among features, in con-
trast with Equation 10. More precisely, in Equation 10, if 𝑥+𝛿 overly
concentrates on compromising feature ℎ𝑖, the gradient magnitude
associated with ℎ𝑖 should be considerable, so as to shift optimization
attention towards ℎ𝑖. When coming to Equation 11, 𝑓𝑖(ℎ𝑇 𝑖 (𝑥+𝛿)) is
coupled with a counteracting force term 1 𝐾𝑓′ 𝑖 (ℎ𝑇 𝑖 (𝑥+𝛿))ℎ𝑇 𝑖 (𝑥+𝛿)2.
The magnitude of the countering term is proportionally related to the
gradient magnitude associated with ℎ𝑖, thus ensuring that features
that are dominantly corrupted in Equation 10 bear greater regulation
in Equation 11. Therefore, the pixel-level deletion prior is qualified
as a corrective mechanism, encouraging a more balanced corruption
across features, i.e., Theorem 3.3.
3.4 Region-based Soft Removal Prior
In Equation 11, we observe that the effectiveness of the counteracting
force term scales linearly with 𝐾, the total number of pixels of 𝑥.
The inherently high number of pixels in typical images may lead
to a reduction in the intended counteracting effect. To mitigate this
problem, we introduce the region-based soft removal prior. The
core idea of the region-based soft removal prior is straightforward:
as shown in Figure 1, it groups multiple contiguous pixels into a
region, analogous to treating a group of pixels as a single entity
much like the single pixel in the pixel-level removal prior. Doing
2Based on mathematical principles, as long as 𝑓𝑖 is monotonic, it can be derived that
the latter term always act as a counteracting force to the preceding term, regardless of
the sign of 𝑓𝑖 or ℎ𝑇 𝑖 (𝑥+𝛿).
Transferable Adversarial Examples with Bayesian Approach Conference acronym ’XX, June 03–05, 2018, Woodstock, NY
Table 1: The attack success rates (%) on six normally-trained
models. The adversarial examples are crafted in Inc-v3, Inc-v4,
IncRes-v2, and Res-152, respectively. The best attack results are
highlighted in bold. "-" denotes the white-box scenario.
Proxy Attack Inc-v3 Inc-v4 IncRes-v2 Res-50 Res-101 Res-152
Inc-v3
MI - 50.3 46.6 45.0 40.7 39.6
DI - 48.1 37.4 37.7 32.0 30.2
PI - 55.4 49.0 49.1 44.1 43.4
SSA - 64.3 58.2 54.9 51.4 49.1
PAM - 74.8 75.0 67.6 68.9 62.6
BSR - 94.3 92.9 91.5 85.5 88.7
BayAtk - 97.0 95.3 95.6 89.7 92.4
Inc-v4
MI 61.6 - 45.7 46.7 42.4 41.0
DI 53.0 - 35.8 31.9 28.5 30.4
PI 59.5 - 45.2 49.7 41.6 43.5
SSA 68.5 - 55.8 55.5 47.6 47.2
PAM 86.5 - 80.0 78.4 75.4 72.8
BSR 93.8 - 91.6 97.3 87.2 87.4
BayAtk 96.3 - 95.0 98.6 90.4 91.9
IncRes-v2
MI 59.6 52.4 - 47.3 46.2 45.6
DI 54.7 48.3 - 37.9 36.5 34.0
PI 61.4 57.6 - 49.4 46.8 46.1
SSA 75.7 67.3 - 58.7 58.1 54.9
PAM 88.0 84.7 - 75.9 80.1 70.5
BSR 91.1 91.2 - 90.1 88.6 86.0
BayAtk 92.8 95.2 - 93.6 91.1 91.5
Res-152
MI 54.1 48.5 45.2 83.7 85.5 -
DI 56.4 50.7 46.5 81.9 85.0 -
PI 62.7 54.7 47.1 81.4 83.0 -
SSA 65.9 61.7 56.8 91.7 94.0 -
PAM 76.2 73.4 73.8 89.6 98.5 -
BSR 90.9 88.8 95.0 96.5 97.5 -
BayAtk 93.4 91.8 95.8 98.8 98.4 -
this can significantly decrease the value of 𝐾, thereby strengthening
the influence of the counteracting force term.
Moreover, the region-based soft removal prior does not make the
outright elimination of a region; instead, it employs an element-wise
scaling operation on all elements within a region. This soft scaling
serves as a generalized extension of the removal operation, thus it
holds the potential to confer additional advantages (See Section 4.5
for validation).
In practice, we partition 𝑥 into a grid of non-overlapping regions,
i.e., chessboard shape. Then, through random selection, we choose
one region to undergo the element-wise scaling operation. To formal-
ize, the partitioned 𝑥 along with 𝑚 are denoted as 𝑥 = [𝐵1,···,𝐵𝑑]
and 𝑚 = [𝑚1,···,𝑚𝑑], respectively. Each 𝑚𝑖 starts with a value
of 1, and one randomly picked 𝑚𝑖 is filled with a random scalar
between 0 and 1.
Notice that the above process amounts to sampling from a joint
probability density function: one sample from [𝐵1,···,𝐵𝑑] and
another from a uniform distribution over [0, 1]. These sampling
procedures are independent, ensuring that the region-based soft
removal prior adheres to probabilistic principles.
3.5 Adaptive Dynamic Weighting Strategy
The instances drawn from 𝑝(𝑥+𝛿) hold varying amounts of feature
information. For example, a complete removal of a region leads
to a more substantial loss of feature information as compared to a
soft removal. Attacking a less-information instance would yield less
effective adversarial examples. Consequently, the information-rich
instances should be endowed with more significant attention during
the optimization process.
To achieve this, it is necessary to incorporate a weighting mecha-
nism during the optimization process that discriminatively adjusts
according to the amount of feature information present in different
sampled instances. Intuitively, information-rich instances ought to
be more distinguishable by the model, typically reflected through
higher classification confidence. Motivated by this understanding,
we adjust the weighting of the sampled instances in the optimization
process in direct proportion to the model’s confidence in accurately
classifying them as 𝑦. In this way, instances contributing valuable
features are prioritized, thereby potentially leading to more trans-
ferable adversarial examples. Formally, the final loss function of
BayAtk is defined as follows:
𝛿∗ = arg min
𝛿
𝑝(𝑦|𝑥+𝛿,M)𝑝(𝑦|𝑥+𝛿,M)𝑝(𝑥+𝛿|M)
= M((𝑥+𝛿)⊙𝑚𝑖)[𝑦]·M((𝑥+𝛿)⊙𝑚𝑖)[𝑦],
𝑠.𝑡.,||𝛿||∞≤𝜖.
(12)
In Equation 12, the first 𝑝(𝑦|𝑥 +𝛿,M) (or M((𝑥 +𝛿)⊙𝑚𝑖)[𝑦])
represents the weighting factor which is not involved in the gradi-
ent computation during backpropagation and 𝑖 is random integer
between 1 and 𝑑.
3.6 Targeted Version of BayAtk
Algorithm 1 provides a description of the non-targeted version of
BayAtk, whose objective is to cause misclassification without direct-
ing the model towards a specific erroneous prediction. In contrast,
targeted attacks take this a step further. Their goal is not just to make
the model misclassify adversarial examples but to force the model
to predict a specific, predetermined incorrect class. Targeted attack
is more challenging to execute because they require fine-tuning the
adversarial input in such a way that the model consistently arrives at
the chosen, incorrect label. To make BayAtk more versatile, we here
develop the targeted version of BayAtk.
To extend BayAtk to targeted attack scenario, we need to make
some adjustments to Equation 12. The goal of targeted attack is to
ensure that the model classifies 𝑥 +𝛿 into the desired target label.
In other words, we aim to maximize the probability that the model
assigns the target label to 𝑥 +𝛿. Intuitively, this is equivalent to
minimizing the sum of the predicted probabilities for all labels other
than the target label. By reducing the likelihood that the adversarial
example is classified into any label except the target, we can increase
the probability of it being assigned to the target label. Let target label
be denoted as 𝑦𝑡 . The loss function for the target version of BayAtk
can thus be formulated as:
𝛿∗ = arg min
𝛿
𝑝(¬𝑦𝑡|𝑥+𝛿,M)𝑝(¬𝑦𝑡|𝑥+𝛿,M)𝑝(𝑥+𝛿|M)
= M((𝑥+𝛿)⊙𝑚𝑖)[¬𝑦𝑡]·M((𝑥+𝛿)⊙𝑚𝑖)[¬𝑦𝑡],
𝑠.𝑡.,||𝛿||∞≤𝜖.
(13)
In Equation 13, ¬𝑦𝑡 represents the set of all labels except the tar-
get label, i.e., Y−{𝑦𝑡,} where Y is the label space of the model.
Algorithm 2 summarizes the targeted version of BayAtk.
```

## 原文图表

![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](assets/page-04-image-02.png)
![page-04-image-03.png · PDF 第 4 页](assets/page-04-image-03.png)
![page-04-image-04.png · PDF 第 4 页](assets/page-04-image-04.png)

<!-- pdf-extraction:end -->
