---
type: Input transformation-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T07:04:08+00:00'
paper_title: Boosting Adversarial Transferability through Augmentation in Hypothesis Space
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
3. Methodology
In this section, we primarily focus on image classification
tasks to illustrate the design concept of the algorithm. This
does not imply that our method is limited to the image
modality. In fact, our approach can be readily extended to
3D point clouds (described in Sec. 3.6).
3.1. Preliminaries
We refer to the model used by the attacker to craft adversar-
ial examples as the surrogate model, and the model being
attacked as the target model. The classical definition of ad-
versarial examples includes two parts:
• Adversarial: adversarial example xadv can mislead tar-
get model.
• Imperceptible: it is difficult for humans to determine
whether an image is an adversarial example.
In white-box attacks, the surrogate model and the target
model are the same model. Attackers typically model it as
a box-constrained problem as shown below:
arg max
xadv
J (fθ (xadv ), y)
s.t. ∥xadv − xori∥∞ < ϵ, (1)
where fθ (·) is the surrogate model with learnable parame-
ters θ, J (x, y) represents the cross-entropy loss function,
xori is the clean example with groud-truth label y. The at-
tacker aims to search an adversarial example xadv that mis-
leads fθ within the ℓ∞ neighborhood of xori. Therefore,
the radius ϵ is also referred to as the attack budget. In prac-
tice, the perturbation ∆ = xadv − xori is typically treated
as the optimization variable, and the problem is solved by
iteratively updating the perturbation. For instance, the per-
turbation update formula in I-FGSM [17] is:
∆i+1 = ∆i+Clipϵ
{
α · Sign
(
∇xJ
(
fθ (xori + ∆i), y ))} .
(2)
Here, Clipϵ{·} denotes the operation of clipping the portion
of the perturbation that exceeds the budget ϵ back to ϵ, and
α is the iteration step size. For an iterative process of T
steps, it is usually set as α = ϵ/T .
In the transfer attack paradigm, the surrogate model and
the target model are different models, with the latter is typ-
ically not just one. Let the set of target models be denoted
as V = {f1, f2, . . .}. We can restate the objective function
of Eq. (1) in the following form:
arg max
xadv
Efi ∈V
[
J (fi(xadv ), y) ] . (3)
The problem is that the attacker cannot access the infor-
mation of the target model set V , making Eq. (3) intractable.
However, we notice that this problem is similar to few-shot
learning in model generalization research. Given that data
augmentation has proven to be an effective solution to this
problem, could we adopt a similar approach in the study of
transferability and conduct ’model augmentation’? To do
so, we need to analyze the distribution of the target models
and the surrogate model.
3.2. Hypothesis Space
A neural network designed for M-class image classification
can be represented as a function h : x → z, where x ∈
RH×W ×C denotes the input image, and its distribution is
given by p(x). The output z ∈ RM represents the predicted
scores from h. We define the hypothesis space H as the set
of all functions that conform to this form.
19177
We define a functional F (h) =
∫
J (h(x), y) · p(x) dx
to quantify the performance of each hypothesis h ∈ H un-
der the given data distribution. On this basis, we introduce
a pseudo-metric d(h1, h2) = |F (h1) − F (h2)| to measure
the difference between two hypotheses. Furthermore, for
any hypothesis h, we define the neighborhood centered at h
with radius r as the open ball Br (h) = {h′ | d(h, h′) < r}.
It can be proven that such a neighborhood system induces
a topological structure (see Appendix). Our key insight is
that both the surrogate model fθ and target models fi ∈ V
perform well on classification tasks. Therefore, they are in-
cluded in a set H = {h | F (h) < a}, where a is a small
value. Thus, we have V ⊂ Ba(fθ ). Therefore, an ideal aug-
mentation approach is to obtain more models by sampling
the neighborhood of the surrogate model. That is, replace
Eq. (3) with:
arg max
xadv
Eh∈Ba (fθ )
[
J (h(xadv ), y) ] . (4)
However, since the hypothesis space is a function space,
directly sampling the neighborhood of the surrogate model
is challenging. Therefore, we take a step back: we perturb
the surrogate model fθ in the hypothesis space to obtain
neighboring models f ′. Next, we introduce two simple yet
effective augmentation methods.
3.3. Operator Sampling
We consider perturbations of the form f ′ = fθ ◦ op, where
op : RH×W ×C → RH×W ×C is an input transformation op-
erator, and ◦ denotes composition. Our goal is to construct
a set of operators P, corresponding to a set of neighboring
surrogate models, whose distribution within the neighbor-
hood is relatively balanced. In each iteration, we randomly
select Np operators from P for augmentation.
We first select a set of transformation operators that in-
duce small perturbations to the surrogate model, forming
the basic operator set Pb. Then, we obtain some expanded
sets through composition operations to increase the number
of available operators. We define the k-th order extension
set P k b of P as:
P k b = {op1 ◦ op2 ◦ · · · ◦ opk |op1, op2, . . . , opk ∈ Pb}. (5)
In particular, we define P 1 b = Pb.
Clearly, the higher the order, the more operators are
available, and the greater the perturbation on the surrogate
model. Therefore, we control the number of operators at
different orders to be equal, in order to maintain a hierarchi-
cal balance. Specifically, we introduce an integer list Klist
to specify the order of each extension set, and randomly
sample |Pb| operators from each selected extension set to
form P. We use the notation S(A, n) to denote randomly
sampling n times from the set A. Therefore, we have:
P =
⋃
k∈Klist
S(P k b , |Pb|). (6)
Algorithm 1 OPS
Input: Original image xori; Ground truth label y; Attack
budget ϵ; Iterations T and decay factor µ; Level list
Klist; Radius list Rlist; Number of operator samples Np;
Number of perturbation samples Ne.
Output: : Adversarial example xadv .
1: α = ϵ/T , m0 = 0, ∆0 = 0.
2: for i = 0 to T − 1 do
3: ¯g = ∇xJ (f (xori + ∆i), y).
4: Initialize the perturbation set D by Eq. (7).
5: for δ in S(D, Ne) do
6: Initialize the operator set P by Eq. (6).
7: for op in S(P, Np) do
8: ¯g = ¯g + ∇xJ (f (op(xori + ∆i + δ)), y).
9: end for
10: end for
11: Calculate average gradient ¯g = ¯g Ne ×Np +1 .
12: mi+1 = µ · mi + ¯g ∥¯g∥1 .
13: ∆i+1 = ∆i + Clipϵ{α · Sign(mt+1)}.
14: end for
15: return xadv = xori + ∆T .
3.4. Perturbation Sampling
Another form is to add a perturbation δ before the input of
fθ, i.e., f ′(x) = fθ (x + δ). Although this is possible, we
did not include it in the operators discussed in the previ-
ous section because this form has better properties. In fact,
it can be proven that if fθ satisfies the Lipschitz condition,
then d(fθ , f ′) ≤ Cδ, where C is a fixed constant (see Ap-
pendix).
Similar to the previous section, our approach is to uni-
formly sample the same number of perturbations from a se-
ries of open balls with different radii Br = {δ| ∥δ∥∞ < r},
forming the perturbation set D. Then, in each iteration, we
randomly sample Ne perturbations from D for augmenta-
tion. We introduce the list Rlist to specify the radii of the se-
quence of open balls and set the number of samples within
each ball to Ne. Thus, D can be expressed as:
D =
⋃
r∈Rlist
S(Br , Ne). (7)
3.5. Attack Algorithm
Based on the above discussion, formally, we ultimately re-
place Eq. (3) with:
arg max
xadv
E(D,P)E(δ,op)∈D×P
[
J
(
fθ (op(xadv + δ), y )] .
(8)
We adopt MI [5] to solve this problem. The complete al-
gorithm is shown as Algorithm 1. We name it Operator-
Perturbation-based Stochastic Optimization (OPS).
19178
10 100 1000
0
10
20
30
40
50
60
70
80
MI
VMI
VNI
RAP
GRA PGN
NCS
ANDA*
DIM
SIM
DEM
Admix*
AITL*
MaskBlock
SIABSR
DeCoWA
L2T
71.2 74.6 75.3 75.0 76.3
ASR (%)
Running Time (s)
1GB
10 GB
100 GB
Gradient-based Input transformation-based OPSimg (Ours)
Figure 2. Attack success rate (ASR) (%) of adversarial examples crafted on ResNet-18 (CNN-based) when tested on ViT (Transformer-
based). Each disk represents a different attack algorithm, with the size of the disk indicating the maximum memory overhead used during
the entire attack process, and the x-axis representing the algorithm’s runtime. For OPS, the first three disks from left to right correspond
to OPS(4, 0, 0), OPS(7, 0, 0), and OPS(10, 0, 0), followed by 10 disks for OPS(10, Ne, Np), with the specific parameter settings being
Ne = Np = 1, 2, 3, 4, 5, 10, 15, 20, 25, 30. The method marked with * indicates that it only supports input with a batch size of 1.
Remark. The computational overhead of the algorithm pri-
marily arises from the backpropagation during the attack.
In OPS, the number of times this operation is performed is
T · (Np · Ne + 1), so we use the notation OPS(T, Np, Ne)
to distinguish between different configurations.
3.6. Extension to 3D Point Clouds
The discussion in this section is not restricted to specific
modalities. Our experiments include both the image ver-
sion of OPS and the point cloud version of OPS, which
we distinguish as OPSimg and OPSpc. The primary dif-
ference between the two lies in the basic operator set Pb.
For OPSimg, Pb comprises three types of transformations:
(1) commonly used data augmentation transformations, (2)
scale scaling used in SIM [23], and (3) random resizing and
padding used in DIM [60]. For OPSpc, due to limited re-
search, we primarily use rigid body transformations. More
details can be found in Appendix.
```

<!-- pdf-extraction:end -->
