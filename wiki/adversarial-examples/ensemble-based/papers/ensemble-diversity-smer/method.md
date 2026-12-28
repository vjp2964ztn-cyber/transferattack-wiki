---
type: Ensemble-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Ensemble Diversity Facilitates Adversarial Transferability
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/CVPR2024/html/Tang_Ensemble_Diversity_Facilitates_Adversarial_Transferability_CVPR_2024_paper.html
  title: Ensemble Diversity Facilitates Adversarial Transferability
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
3. Methodology
3.1. Preliminaries
The ensemble-based attacks [8] commonly employ the ad-
ditive perturbation δ [7, 11] that is generated from the gra-
dient backward to perturb a benign image x and produce
adversarial example ˆx, i.e. ˆx = x + δ. It is usual to utilize
Lp norm, which can be denoted as ‖δ‖p ≤ ε, to constrain
δ for the imperceptibility. To align with previous works, we
employ L∞ for the following comparisons. The perturbed
image ˆx is expected to fool the image recognition victim f,
i.e. f (ˆx) ⁄= y, where y denotes the ground-truth label of
the image x. Hence, the typical process of the iteratively
24379
gradient-based attack with the single surrogate model can
be described as:
ˆxt+1 = ˆxt + α·sign(∇xJ(f (ˆxt),y)), (1)
where J is the loss function and ˆxt denotes the iteratively
generated adversarial example. The gradient-based attack
can be extended into an ensemble-based method when in-
corporating multiple models. As demonstrated in the results
of MI-FGSM [8], it exhibits superior performance when
applied to ensembles based on logits, a technique widely
adopted in related works [45]. The ensemble operation can
be represented as l(x) = ∑M i=1 ωifi(x), where l(x) denotes
the ensemble logits derived from M surrogates. Thus, in-
corporating cross-entropy loss, the ensemble-based attack
can be expressed as:
ˆxt+1 = ˆxt + α·sign(∇x(−1y · log(softmax(l(x))))),
(2)
where 1y represents the one-hot encoding of ground-truth
label y. SVRE [45] is to mitigate the difference of gener-
ated perturbation between models. Their main contribution,
the internal update, i.e.gm = ∇xJ(ˆxm,y) −∇xJ(ˆxt,y) +
gens t , where the unbiased estimate gm is to reduce the gradi-
ent variance, i.e. generated perturbation diversity between
surrogates and ˆxm denotes the generated adversarial exam-
ple within internal loops. On the one hand, SVRE mitigates
generated gradient diversity to satisfy E(∇xJ(ˆxt,y)) =
gens t that makes generated perturbation from each surrogate
converge. On the other hand, the batch-like optimization
limits the performance when it encounters heterogeneous
victims due to constraining the gradient diversity as shown
in Figure 1 (b).
Therefore, we propose the method utilizing stochas-
tic mini-batch to maximize the perturbation from individ-
ual models with ensemble reweighing using reinforcement
learning for reﬁning model diversity as depicted in the left
of Figure 2.
3.2. Stochastic Mini-batch Perturbing
Considering the diversity of back-propagated gradients [6]
and the inefﬁciency of methods mitigating diversity, partic-
ularly in cross-architecture attacks as depicted in Figure 1
(b), we propose a straightforward approach to exploit di-
versity by treating each surrogate as an individual. Thus,
the iterative perturbation optimization resembles mini-batch
optimization, wherein the iterative mini-batch perturbation
is solely derived from the current surrogate. For ensemble-
based attacks, M ensemble surrogates can be denoted as
{f1,f2,...,fM}. The initial perturbation can be assumed
as {0}C×H×W which can be denoted in the right of Figure
2. In most gradient-based iterative attack methods, pertur-
bation will be constantly optimized using gradient ascent
after every iteration.
Therefore, we employ internal iterative perturbing to
search the optimal direction for producing the outer per-
turbation. The ultimate desire is to produce the optimal
perturbation, i.e. δ∗, and perturb the benign image, i.e.
ˆx = x + δ∗, for fooling the entire ensemble surrogates as
much as possible. Hence, the perturbation iterative genera-
tion G(x) resembles the perturbation optimization, and the
process can be formulated as:
δ∗ = inf
x
G(x), (3)
where the expectation is to satisfy E[‖G(x) −δ∗‖] ≤ ϵ.
In the k inner loop, a single surrogate model is randomly
selected to perform a one-step perturbation. It is essen-
tial to note that each surrogate model holds equal impor-
tance, requiring us to traverse all surrogate models after
M loops. The model selected for generating stochastic
mini-batches is determined by ξ, a stochastic sequence of
model indices following the aforementioned selection pro-
tocol. Each model assesses the input image and generates
scores, and the perturbation can achieve its optimal value
for the current model following gradient calculation in the
current loop. Consequently, the update for each inner loop
can be described as:
˜xk+1 = ˜xk + α·sign(∇xJ(fξk (˜xk),y)). (4)
The current adversarial example ˜xk+1 is derived from the
former one ˜xk. G(xk) = α · sign(∇xJ(fξk (˜xk),y))
denotes the perturbation generation, and it is bounded as
‖G(x)‖∞ ≤ ε. Consequently, the search process can be
demonstrated as:
ˆx = arg max
x
J(fξ(x),y). (5)
3.3. Ensemble Reweighing
To enhance the impact of diverse perturbations, we propose
differentiating diversity further by individual models. Given
the unknown speciﬁc expected adversarial examples, we
utilize unsupervised ensemble reweighing with reinforce-
ment learning to optimize the process, as outlined in Al-
gorithm 1. In each loop, the weights {ω1,ω2,...,ωM}
serve as the agents to be optimized through reinforcement
learning, with updates based on the reward R. The ultimate
goal is to generate perturbations that threaten all surrogate
models, maximizing the total attack rewards, i.e.Rtotal =
max ∑T×K j=1 Rj. It is important to note that each update in
the reinforcement process relies solely on the immediately
preceding result ˜xk, and the subsequent results are unpre-
dictable. Empirical evidence suggests that maximizing the
attack loss J leads to optimal attack performance, while the
ensemble surrogates are accessible. Therefore, it is practi-
cal to maximize the internal reward Rj and conduct model-
based reinforcement learning for the update. We simplify
24380
Base Attack Adversarial Training Transformation-based Method Robust Vision Transformer
Inc-v3ens3 Inc-v3ens4 IncRes-v2ens Average R&P NIPS-r3 Bit-R JPEG FD ComDefend Average RVT-S∗ Drvit Vit+DAT Average
I-FGSM
Ens [8] 27.1 24.5 15.7 22.4 15.2 18.9 26.0 41.8 37.1 56.0 32.5 31.8 33.9 20.1 28.6
SVRE [45] 40.1 37.3 24.8 34.0 25.0 34.1 31.0 62.1 50.4 67.0 44.9 40.6 39.0 24.0 34.5
AdaEA [6] 35.4 31.8 18.6 28.6 17.9 28.0 46.5 66.8 53.9 82.8 49.3 42.4 43.9 25.3 37.2
SMER 57.9 51.0 38.8 49.2 38.1 50.0 47.1 75.7 57.2 93.9 60.3 49.6 44.4 29.3 41.1
MI-FGSM
Ens [8] 50.5 49.3 32.3 44.0 33.0 44.6 39.7 75.9 62.8 77.5 55.6 60.0 59.2 39.5 52.9
SVRE [45] 64.5 59.0 39.1 54.2 40.7 59.5 43.4 89.1 73.3 86.6 65.4 70.6 66.6 44.0 60.4
AdaEA [6] 45.5 41.4 24.2 37.0 26.1 41.9 69.8 81.4 73.6 91.1 64.0 59.1 59.5 37.5 52.0
SMER 75.2 66.0 45.2 62.1 53.7 70.6 83.2 94.2 88.9 98.6 81.6 75.2 69.9 48.6 64.6
TIM
Ens [8] 73.5 68.1 59.7 67.1 60.5 67.2 49.3 82.6 74.8 85.1 69.9 52.8 69.1 40.7 54.2
SVRE [45] 87.9 85.6 79.7 84.4 80.2 83.8 62.3 92.0 84.0 92.2 82.4 65.9 77.1 47.0 63.3
AdaEA [6] 82.1 79.7 74.0 78.6 72.6 76.9 87.1 85.0 87.7 94.1 83.9 60.9 75.3 42.3 59.5
SMER 92.5 89.6 86.1 89.4 85.2 88.7 93.9 95.4 95.3 98.3 92.8 77.9 82.1 58.5 72.8
TI-DIM
Ens [8] 87.4 84.3 77.6 83.1 81.2 85.7 63.0 91.7 84.3 91.9 83.0 58.2 72.9 42.7 57.9
SVRE [45] 95.3 93.7 90.1 93.0 91.9 93.2 72.9 96.5 90.8 96.0 90.2 75.7 84.5 54.7 71.6
AdaEA [6] 84.8 83.6 78.1 82.2 76.9 81.6 89.8 88.6 90.5 90.9 86.4 63.4 77.8 44.7 62.0
SMER 98.2 96.3 94.7 96.4 95.2 96.3 98.3 98.8 98.7 99.1 97.7 88.4 89.9 71.5 83.3
Table 1. The ASR (%) on adversarial training, transformation-based methods and robust ViTs between Ens, SVRE, AdaEA and SMER.
The adversarial examples are generated on four ensemble surrogates: Inc-v3, IncRes-v2, Res-101 and Inc-v4, with four attack baselines.
Rj to R, which can be described as:
R = max
˜xk
J(
M∑
i=1
ωifi(˜xk),y). (6)
However, to conduct the update scheme in practice, we
transform the reward function to a minimized loss. From
our observation, loss JR = − ln(R) contributes positive
results to optimizing weights w, and stochastic gradient de-
scent optimizer (SGD) is efﬁcient in this task of limited iter-
ation for parameterized weights. The update scheme for the
weights w is denoted as Sh in Algorithm 1. The objective
function can be written as:
w = arg min
˜xk
JR(
M∑
i=1
ωifi(˜xk),y). (7)
The objective function of the SMER can be eventually sum-
marized as:
ˆx = arg max
x
J(ωξfξ(x),y) −JR(
M∑
i=1
ωifi(x),y). (8)
```

<!-- pdf-extraction:end -->
