---
type: Input transformation-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Foolmix: Strengthen the Transferability of Adversarial Examples by Dual-Blending and Direction
  Update Strategy'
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
for further performance enhancements.
III. THE DESIGN OF FOOLMIX
In the methodology section, we first introduce our motiva-
tion, and then introduce our proposed Foolmix in two parts.
A. Motivation
Our method is called Foolmix, and we are motivated by
the following defects of Admix: 1. Admix requires multiple
images of other classes in the dataset for blending operations,
which can be fatal in certain realistic scenarios, such as when
we do not have any other-class images. 2. The semantically
clear images of other-class are too directional, causing the
admix image to only get closer to a single other-class boundary
Fig. 2. Prediction of a random pixel-block in the [0, 1] uniform distribution
by different models.
TABLE II
THE top-5 PREDICTION OF A RANDOM PIXEL-BLOCK IN THE [0, 1]
UNIFORM DISTRIBUTION ON INC-V3 MODEL
after each blending operation. This limits its transferability.
3. The gradient computation just escapes from the original
class region but does not penetrate into multiple other-class
adversarial regions in the latent space, which also limits its
transferability.
Therefore, according to the above defects and the hypothesis
based on Figure 1 and Table I, that allowing the generated
adversarial examples to express more other-class features in
the latent space can enhance its transferability, we propose
Foolmix. The method, a. does not require any other-class
images in the dataset; b. almost evenly approaches the bound-
aries of all other classes by doing the blending operation only
once; c. can penetrate into multiple other-class adversarial
regions in the latent space.
Firstly, we introduce how we did a and b. To achieve these
two points, we have to face a question: Is there an image that
can express information from multiple classes? The answer is
yes, for example, in the case of an image containing objects
of more than one class. But this does not solve the drawback
of needing other-class images, so we have to think of another
way. As shown in Figure 2, we observe that a random RGB
pixel-block of size 224 × 224 in the [0, 1] uniform distribution
(normal image size and range) is uncertain for each pre-trained
model in terms of its classification. Table II displays the
top-5 prediction labels of a randomly generated pixel-block,
along with their corresponding confidence levels. Although we
can find that its output class is “dishwasher”, the maximum
confidence is only 0.75%, and we can see that its top-5 classes
have no similarity, the confidence gap is extremely small (their
logits output before softmax will be even closer). For the
machine, instead of saying that the random pixel-blocks do not
belong to any of the classes, it is better to say that they belong
to any of the classes. Thus, it is reasonable to hypothesize that
blending random pixel-blocks with the original image in some
proportion can lead to it being closer to almost all other-class
regions evenly. We next introduce our Foolmix in two parts,
using this hypothesis as a springboard.
B. Part I: The Dual-Blending Strategy
As shown in Figure 3, for easy understanding, the principle
is explained here in an idealized way with a two-dimensional
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
LI et al.: FOOLMIX: STRENGTHEN THE TRANSFERABILITY OF ADVERSARIAL EXAMPLES 5289
Fig. 3. Illustration of the mechanism in Foolmix’s Part I. (a): The blended x ′
is evenly away from the original x and close to other-class boundaries. (b): x ′
helps the generated adversaries xadv cross the original boundary easier into
the adversarial region. (c): The random labels help xadv to penetrate into the
adversarial regions of multiple other classes.
Fig. 4. Mapping relationships between blended images and random
other-class labels of Foolmix’s Part I. Take N = 3 as an example. (a): The
one-to-N relationship. (b): The one-to-one relationship. (c): The N-to-N
relationship (the other-classes correspond to each x ′ may different).
space, where x is the original image, inside the triangle is
the original class region, and outside is the adversarial region.
As shown in Figure 3a, a random pixel-block is blended with
the original image in a certain proportion to generate a blended
image (x ′). Since the confidence of all classes is almost
identical for a random pixel-block, we can tentatively consider
the x ′ as any point on a circle that is evenly away from the
original point. In order to exploit the information of random
pixel-blocks without affecting the performance of the white-
box attack, Foolmix uses a primary-secondary relationship for
the blending operation. Specifically, we take the original image
x as the primary image and blend it with the random pixel-
block p.
x ′ = δ · x + ˜δ · p = δ · (x + ζ · p), (3)
where ζ = ˜δ/δ, δ ∈ (0, 1] and ˜δ ∈ [0, δ] control the proportion
of the original image and random pixel-blocks in the blended
image, respectively. In this way, it is ensured that the random
pixel-block p always occupies a minor portion of the blended
image x ′.
After the above blending operation, the blended image x ′
will be easier to cross the original boundary to the adversarial
region by only performing gradient computation away from
the original class region, as shown in Figure 3b. However,
this is not enough (Admix’s defect 3), to make the adversarial
examples reliably transferable, we aim to penetrate the adver-
sarial region and simulate the multiple other-class features
in the latent space. By exploiting the similarity of random
pixel-blocks to all classes and the orientation of gradients,
we can make the generated adversaries xadv easily simulate
the latent features of any other-class. As shown in Figure 3c,
a negative direction of the other-class gradient is proportionally
blended with the original class gradient, thus making the
generated adversarial example penetrate into the other-class
Fig. 5. Illustration of adversarial examples that are globally far away from
the original region boundary.
region while moving away from the original region to simulate
as many other-class latent features as possible to enhance its
transferability. The operation is divided into two steps: the first
is building a set of other-class random labels L{l : lrand ̸= y}
and then computing their integrated gradient by Eq.4.
glens (x, p, δ) = 1 z ∑ l∈L ∇x J (δ · (x + ζ · p), l; θ ), (4)
where z denotes the number of other-class random labels
l ∈ L for each round. Then we calculate the average blending
gradient on a set of blended images {x ′} of the input x,
by changing the value of δ or selecting different add-in random
pixel-blocks p in Eq.3, after we blend the original class
gradient and the other-class integrated gradient.
¯gmi x t = 1 n · m ∑ p∈P m−1∑ i=0 ( ∇xadv t J (δi · (xadv t
+ ζ · p), y; θ ) − β · glens (xadv t , p, δi ) ) , (5)
where t ∈ T is the number of steps, m denotes the number
of scale transformations performed on the blended image,
n denotes the number of random pixel-blocks p ∈ P, and
β control the proportion of the integrated gradients of the
random labels. Also, as shown in Figure 4, depending on the
different settings of n and z, Foolmix can map a set of random
pixel-blocks and a set of random labels in optional one-to-one,
one-to-N, and N-to-N relationships.
Foolmix uses different random pixel-blocks to increase the
uncertainty and diversity of the input, which enhances the
diversity and robustness of the adversarial examples. Further-
more, these random pixel-blocks do not directly guide the sam-
ples towards specific class boundaries. Instead, they increase
the randomness of exploration in the multi-dimensional latent
space, enabling the samples to explore a wider range of
adversarial directions.
C. Part II: Update of Forward Direction
Since other-class labels are random, they lead to directional
uncertainty in the latent multidimensional space, lowering the
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
5290 IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY, VOL. 19, 2024
robustness of the example. To mitigate this problem left by
Part I, we propose a novel update method to adjust the spatial
starting forward direction, so that the adversarial examples
can be globally far away from the original region when they
infiltrate into the adversarial region. We propose two goals:
1. to move further away from the original class boundary;
2. to assist the adversarial example in adjusting forward and
penetrating directions.
Therefore, we need a clearer way forward after Part I
generates the adversarial examples. We borrowed the prin-
ciple of DeepFool [31] using the shortest distance from a
point to the plane, but the purpose is different: DeepFool
aims to make the original samples close to the adversarial
boundary, while we aim to make the adversaries away from the
original boundary (increase the shortest distance). As shown
in Figure 5, since the classification boundary of DNN is
nonlinear, the adversarial example is likely to be away from
a local original class boundary while close to another local
original class boundary. So, we want to discuss how to make
the output of Part I globally as far as possible from the
original boundary after it is adversarial. Therefore, we came
up with the top-k (k > 1) classification. For the adversarial
examples generated in each round (no original class in top-
k), compared to other classifications, top-k classifications have
higher confidence, making it both less likely to overfit on
the top-1 classification and easier to find a way forward that
penetrates multi-class regions, improving the transferability
after updating the direction. So, we generate a global shortest
distance direction d(xadv t ) to the original boundary for xadv t
under the ∞-norm as follows:
ftopk (x) = 1 k ∑ q∈Q fq (x) s.t. y /∈ Q, (6)
ωc(x) = ∇x fc(x; θ ), (7)
d
(
xadv t
)
=
⏐⏐ fy ( xadv t ) − ftopk ( xadv t )⏐⏐ ‖‖ωy ( xadv t ) − ωtopk ( xadv t )‖‖ 1
· sign
(
ωy
(
xadv t
)
− ωtopk
(
xadv t
))
, (8)
where Q denotes the set of top-k classifications, c can be
denoted as any category, and fc(·) denotes the output of logits
corresponding to class c. Eventually, for each round, we will
get a d(xadv t ) which will be subtracted to xadv t to update the
forward direction while globally moving far away from the
original boundary.
xadv t = xadv t − γ · d ( xadv t ) · α · M mean (⏐⏐d ( xadv t )⏐⏐) , (9)
where α is the step size and mean(·) is the mean operation,
while we use γ to control the update strength of the forward
direction d(xadv t ). M represents the maximum pixel value of
the image (as the above formulas are based on the normal
pixel value range of the image, for example, for normalized
images, M = 1.0).
The proposed Foolmix could be integrated with any
gradient-based or other transformation-based methods except
for SIM. We summarize the algorithm of Foolmix integrated
into MI-FGSM in Algorithm 1.
Algorithm 1 The Foolmix Attack Algorithm
Input: A classifier f with parameters θ, loss function J and
an original raw example x with ground-truth label y
Input: The maximum perturbation ϵ, number of iterations T
and decay factor µ
Input: The number of: scale transformation m, random
pixel-blocks n, random other-class labels z and top-k
classifications k
Input: The strength of: random pixel-blocks ζ , random
other-class labels β and perturbation direction update γ
Output: An adversarial example xadv ∈ Bϵ (x).
1: α = ϵ/T ; g0 = 0; xadv 0 = x
2: for tinrange(T ) do
3: Get the set Q of top-k classifications by f (xadv t )
4: if ynot inQ then
5: Get the integrate logits output ftopk (xadv t ) corre-
sponding to the k classes by Eq.(6)
6: Get the ωy(xadv t ) and ωtopk (xadv t ) by Eq.(7)
7: Get the update direction d(xadv t ) by Eq.(8)
8: Adjust the xadv t ∈ Bϵ (x) after updating the forward
direction by Eq.(9)
9: end if
10: Generate a set P of n random pixel-blocks in [0, 1]
11: Generate a set L of z random other-class labels for each
random pixel-block
12: Calculate the integrate gradient glens of random labels
by Eq.(4)
13: Calculate the average blended gradient ¯gmi x t by Eq.(5)
14: Update the enhanced momentum gt :
gt+1 = µ · gt + ¯gmi x t
∥ ¯gmi x t ∥1
15: Update xadv t by applying the gradient sign:
xadv t+1 = Bϵ (xadv t + α · sign(gt+1))
16: end for
```

## 原文图表

![fig2-random-pixel-block.png · PDF 第 3 页](assets/fig2-random-pixel-block.png)
![fig3-mechanism-part1.png · PDF 第 4 页](assets/fig3-mechanism-part1.png)
![fig4-mapping-relationships.png · PDF 第 4 页](assets/fig4-mapping-relationships.png)
![fig5-globally-far-from-boundary.png · PDF 第 4 页](assets/fig5-globally-far-from-boundary.png)
![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)

<!-- pdf-extraction:end -->
