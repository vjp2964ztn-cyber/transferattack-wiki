---
type: Advanced objective
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Disrupting Semantic and Abstract Features for Better Adversarial Transferability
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
have predominantly done.
3 METHOD
3.1 Preliminaries
Given a classifier 𝑓(𝑥; 𝜃) with parameters 𝜃, where 𝑥 is the benign
image with the ground-truth label 𝑦. Adversarial attacks aim to add
imperceptible perturbation to the clean image to craft an adversarial
example 𝑥𝑎𝑑𝑣, which satisfies ∥𝑥𝑎𝑑𝑣 −𝑥∥𝑝 ≤ 𝜖, and mislead the
classifier, i.e., 𝑓(𝑥𝑎𝑑𝑣; 𝜃) ≠ 𝑦. The process of generating adversarial
examples can be formulated as an optimization problem:
𝑥𝑎𝑑𝑣 = argmax
𝑥′
𝐽(𝑥′,𝑦; 𝜃), 𝑠.𝑡.∥𝑥′−𝑥∥𝑝 ≤𝜖, (1)
where 𝐽(·) denotes the objective loss function (e.g., cross-entropy
loss), and 𝜖 represents the upper bound of perturbation applied to
the image. To ensure consistency with previous works [5, 22], we
focus on untargeted attacks and set 𝑝 = ∞ in this work.
3.2 Motivation
Since DNNs often share similar features [54], feature-based at-
tacks [17, 64] aim to disrupt intermediate-level features to improve
adversarial transferability. Existing feature-level attacks [49, 63]
mainly perturb features using a weight matrix, which is computed
on several transformed images to identify important features. We
observe that these attacks mainly manipulate semantic information
to figure out important features. From the perspective of the fre-
quency domain, most of the semantic information in natural images
is located in the low-frequency components of the spectrum [12, 40].
However, many studies [41, 50] have shown that CNNs tend to rely
on high-frequency components for predictions, which are related
to the abstract information in the image, e.g., textures and edges.
Based on the above analysis, we notice that current feature-level
attacks derive weight matrix mainly from semantic information,
which might limit the adversarial transferability. It inspires us to
explore the possibility of generating a weight matrix by jointly per-
turbing the semantic (low-frequency) and abstract (high-frequency)
information of the image to enhance the adversarial transferability.
To validate the significance of high-frequency components in
identifying the critical features for adversarial transferability, we
add random noise to the high-frequency component to calculate
the weight matrix, following the methodology proposed in FIA [49].
Specifically, we progressively expand a square perturbation region
from the lower-right corner of the frequency spectrum toward the
upper-left, thereby covering a broader range of high-frequency
bands. For an input image of size 299 × 299 × 3, we define the
high-frequency region as a square area of size 𝜏×𝜏 located at the
lower-right corner of the frequency map, where 𝜏 ∈{40, 140, 240}.
We adopt MIM as our backbone attack. The adversarial examples
are generated on the Inc-v3 model and evaluated in the other seven
models as outlined in Sec. 4.1.
Fig. 2 (a) shows the experiment results. We can observe that
perturbing the high-frequency region results in a higher attack
success rate of attacking the seven models compared to the baseline
approach. Notably, there is an observable enhancement in attack
performance correlating with the expansion of the perturbed region.
These findings corroborate the hypothesis that the disruption of
high-frequency components, which encapsulate abstract informa-
tion, plays a critical role in effectively pinpointing pivotal features
that augment transferability. Furthermore, increasing the extent of
frequency component perturbation contributes to more transferable
adversarial examples.
3.3 Frequency Domain Perturbation
Based on the above analysis, the disruption of high-frequency com-
ponents is beneficial in generating adversarial examples. High-
frequency components are generally associated with abstract fea-
tures, such as textures and edges, whereas low-frequency compo-
nents correspond to semantic features. Consequently, perturbing
the entire frequency spectrum facilitates the concurrent disturbance
of both semantic and abstract features. It is noteworthy that the
low-frequency components, especially the top-left elements in the
frequency spectrum, play a crucial role in semantic features. Even
little perturbation can significantly alter the semantic features, re-
sulting in a recovered image that deviates substantially from the
original ones. Inspired by the Admix technique [45], we propose a
novel method termed Self-Mix, which operates in the frequency
domain to effectively disrupt discriminative features while preserv-
ing the semantic content of the image. Specifically, let D and D−1
denote the Discrete Cosine Transform (DCT) and its inverse (IDCT),
respectively. Given an input image 𝑥, we first compute its frequency
representation D(𝑥) and then apply a random rotation by an angle
𝛽 in the spectral domain. The rotated spectrum is subsequently
combined with the original spectrum to form a modified represen-
tation, which is then transformed back to the spatial domain using
D−1. The process is mathematically represented as:
Self-Mix(𝑥,𝜇,𝛽) = D−1 [D(𝑥)+𝜇·R(D(𝑥),𝛽)], (2)
where 𝜇 ∈ [0, 1] is the mixing strength and R(·) indicates the
rotation operation. Since the added spectrum is derived from the
original spectrum, and the original spectrum has a dominant pres-
ence, this approach ensures that the image recovered through IDCT
does not lose substantial content.
MM ’25, October 27–31, 2025, Dublin, Ireland Luo et al.
MIM Freq. 40-299 Freq. 140-299 Freq. 240-299
VGG-16 Inc-v4 IncRes-v2 Res152-v2 Inc-v3𝑒𝑛𝑠3 Inc-v3𝑒𝑛𝑠4 IncRes-v2 𝑒𝑛𝑠
20
40
60Attack success rates (%)
(a) Attack success rates (%) on seven black-box models with var-
ious sizes of perturbed region in the high-frequency space. The
adversarial examples are generated on Inc-v3.
Original Image
 Freq. 40-299
 Freq. 140-299
 Freq. 240-299
(b) Raw image and the recovered images with various sizes of the
perturbing region in the high-frequency space by IDCT.
Figure 2: Attack performance by perturbing various sizes of high-frequency components and the visualization of corresponding
recovered images.
3.4 Balancing the Semantic and Abstract
Feature Disruption
Although Self-Mix can perturb both abstract and semantic features,
it does not perturb these two features with equal intensity. As shown
in Fig. 2 (b), disrupting high-frequency components has little effect
on the image’s semantic content. In the frequency domain, the
proportion of low-frequency information is considerably smaller
than high-frequency information. Moreover, the Self-Mix on the
frequency spectrum induces minor perturbations in the semantic
features. Thus, introducing equal-intensity perturbations directly
across the frequency domain leads to an imbalance in the degree
of perturbation for abstract and semantic features. This leads to
a predominant focus on abstract features, while making semantic
features receive less attention when identifying crucial features. In
other words, the attacker disrupts more abstract features, leaving a
greater portion of semantic features unaltered. This could render
the meticulously designed adversarial examples less transferable.
Therefore, it is crucial to strike a balance between the perturbation
of these two kinds of features.
To achieve this, we perform additional transformations on the
benign image before applying Self-Mix to disrupt its semantic
information. Specifically, we arbitrarily partition the original im-
age into 𝑛𝑏 ×𝑛𝑏 blocks and randomly replace them with blocks
from images of different categories. We refer to this operation as
BlockMix, which is defined as follows:
BlockMix(𝑥, ˜𝑥)𝑖,𝑗 =
{
˜𝑥𝑖,𝑗 , with probability 1 −𝑝
𝑥𝑖,𝑗 , with probability 𝑝 , (3)
where BlockMix(𝑥, ˜𝑥)𝑖,𝑗 denotes the resulting image block at po-
sition (𝑖,𝑗), 𝑥𝑖,𝑗 corresponds to the block from the original image
𝑥, and ˜𝑥𝑖,𝑗 corresponds to the block from an image ˜𝑥 sampled from
a different category.
Note that BlockMix primarily disrupts semantic information by
altering image content. Subsequent Self-Mix perturb both high-
and low-frequency components, thereby distorting abstract fea-
tures along with certain semantic details. By combining these two
approaches, a balance is achieved in terms of disrupting both ab-
stract and semantic features, ensuring appropriate attention is paid
to both when identifying key features.
Algorithm 1 Semantic and Abstract Features Disruption
Input: The original clean image 𝑥 with ground-truth label 𝑦,
classification model 𝑓 .
Parameter: Target layer 𝑘, keep probability 𝑝, the mixing strength
𝜇, angle of rotation 𝛽, ensemble number 𝑁 , max perturbation 𝜖,
the number of iteration 𝑇 .
Output: The adversarial example 𝑥adv 𝑇 .
1: Let Δ = 0, 𝑔0 = 0, 𝜇 = 1, 𝛼 = 𝜖/𝑇
2: for 𝑛 = 0 to 𝑁 − 1 do ⊲ Calculating the weight matrix
3: Random sample an image ˜𝑥 from other category
4: 𝑥𝐵 = BlockMix(𝑥, ˜𝑥)
5: 𝑥𝑆𝑀 = Self-Mix(𝑥𝐵,𝜇,𝛽)
6: Δ ← Δ + 𝜕𝐽(𝑥𝑆𝑀 ,𝑦;𝜃) 𝜕𝑓𝑘 (𝑥)
7: end for
8: Δ ← Δ/∥Δ∥2
9: Construct objective: 𝐿(𝑥adv) = ˝(Δ ⊙𝑓𝑘(𝑥adv))
10: 𝑥adv 0 = 𝑥 ⊲ Update 𝑥adv by MIM
11: for 𝑡 = 0 to 𝑇 − 1 do
12: 𝑔𝑡+1 = 𝜇·𝑔𝑡 + ∇𝑥 𝐿(𝑥 adv 𝑡 ) ∥∇𝑥 𝐿(𝑥 adv 𝑡 )∥1
13: 𝑥adv 𝑡+1 = Clip𝑥,𝜖(𝑥adv 𝑡 −𝛼· sign(𝑔𝑡+1))
14: end for
15: return 𝑥adv 𝑇
3.5 Attack Algorithm
Based on the process of perturbation on semantic and abstract fea-
tures, we refer to our proposed attack as Semantic and Abstract
FEatures disRuption (SAFER). Specifically, we produce multiple
transformed input images by applying BlockMix followed by Self-
Mix. After that, we use the same strategy as FIA by calculating
the average gradient w.r.t. the intermediate-level features of trans-
formed images as the weight matrix to measure feature importance,
which highlights consistently crucial semantic and abstract features
for classification. Then, we utilize the sum of the element-wise
product of the weight matrix and feature spectrum as the advanced
objective function and adopt MIM as the backbone attack to guide
the generation of adversarial example 𝑥𝑎𝑑𝑣. The advanced objective
function can be summarized as:
𝐿(𝑥𝑎𝑑𝑣) = ∑︁ (Δ ⊙𝑓𝑘(𝑥𝑎𝑑𝑣)), (4)
Disrupting Semantic and Abstract Features for Better Adversarial Transferability MM ’25, October 27–31, 2025, Dublin, Ireland
where Δ is the weight matrix and 𝑓𝑘(𝑥𝑎𝑑𝑣) is the 𝑘-th layer fea-
ture. By explicitly encouraging perturbations that simultaneously
disrupt both abstract and semantic features, SAFER significantly en-
hances adversarial transferability. The overall procedure is detailed
```

## 原文图表

![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](assets/page-04-image-02.png)
![page-04-image-03.png · PDF 第 4 页](assets/page-04-image-03.png)
![page-04-image-04.png · PDF 第 4 页](assets/page-04-image-04.png)

<!-- pdf-extraction:end -->
