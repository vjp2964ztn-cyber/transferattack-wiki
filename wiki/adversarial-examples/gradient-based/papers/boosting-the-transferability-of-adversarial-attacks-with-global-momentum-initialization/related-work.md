---
type: Gradient-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-08T14:00:38+00:00'
paper_title: Boosting the transferability of adversarial attacks with global momentum initialization
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Work
In this section, we introduce some mainstream attack
algorithms from the perspectives of gradient optimization
and input transformation. We also provide a brief overview
of related advanced defense methods.
2.1. Gradient Optimization Attacks
Fast Gradient Sign Method (FGSM) (Goodfellow
et al., 2015). FGSM generates an adversarial example for
only one step with the aim of maximizing the loss function:
𝑥𝑎𝑑𝑣 =𝑥𝑐𝑙𝑒𝑎𝑛 +𝜖 ⋅ sign(∇𝑥𝐽(𝑥𝑐𝑙𝑒𝑎𝑛,𝑦)),
where sign(·) represents the sign function.
Iterative Fast Gradient Sign Method (I-FGSM) (Ku-
rakin et al., 2018). In contrast to FGSM, I-FGSM divides
one iteration into multiple small steps:
𝑥𝑎𝑑𝑣 𝑡+1 =𝑥𝑎𝑑𝑣 𝑡 +𝛼 ⋅ sign(∇𝑥𝐽(𝑥𝑎𝑑𝑣 𝑡 ,𝑦)),
where 𝛼 = 𝜖∕𝑇 is the step size of each attack and 𝑇 is the
number of attack steps.
Momentum Iterative Fast Gradient Sign Method
(MI-FGSM) (Dong et al., 2017). Compared with white-box
attacks, MI-FGSM integrates the momentum knowledge
2
J. Wang et al.
(a)
MI-FGSM GI-MI-FGSM
NI-FGSM GI-NI-FGSM
Original Image (b)
Figure 2. (a) shows the effect of the transfer attack at different step sizes. scale_2 and scale_10 show the results of the attack
when the step size is enlarged by two times and ten times, respectively. (b) shows the adversarial examples under different
attack methods. All the adversarial examples are generated with Inc-v3.
x
𝑥𝑥𝐶𝐶𝐶𝐶
𝑥𝑥𝑝𝑝𝑝𝑝𝑝𝑝
𝑥𝑥𝐺𝐺𝐺𝐺−𝐶𝐶𝐶𝐶
Momentum Initialization Traditional Attack
Pre-attack Initialization Attack (Ours)
Figure 3. Visualisation of the attack process. CT (Lin et al.,
2020) represents the combination of three transformation
methods: DIM (Xie et al., 2019), TIM (Dong et al., 2019),
SIM (Lin et al., 2020). 𝑥 represents the original data point
and 𝑥𝐶𝑇 represents the adversarial example obtained under
original CT-FGSM. 𝑥𝑝𝑟𝑒 and 𝑥𝐺𝐼−𝐶𝑇 denote the overall
process of the pre-attack as well as the formal attack.
into attack to help the attack direction jump out of the local
optimum:
𝑔𝑡+1 =𝜇 ⋅ 𝑔𝑡 +
∇𝑥𝐽(𝑥𝑎𝑑𝑣 𝑡 ,𝑦)
||∇𝑥𝐽(𝑥𝑎𝑑𝑣 𝑡 ,𝑦)||1 ,
𝑥𝑎𝑑𝑣 𝑡+1 =𝑥𝑎𝑑𝑣 𝑡 +𝛼 ⋅ sign(𝑔𝑡+1),
(1)
where 𝜇 is the decay factor and 𝑔0 = 0.
Nesterov Iterative Fast Gradient Sign Method (NI-
FGSM) (Lin et al., 2020). NI-FGSM uses Nesterov’s accel-
erated gradient (Nesterov, 1983) 𝑥𝑎𝑑𝑣 𝑡 +𝛼 ⋅ 𝜇 ⋅ 𝑔𝑡 to replace
𝑥𝑎𝑑𝑣 𝑡 in Eq. (1):
𝑔𝑡+1 =𝜇 ⋅ 𝑔𝑡 +
∇𝑥𝐽(𝑥𝑎𝑑𝑣 𝑡 +𝛼 ⋅ 𝜇 ⋅ 𝑔𝑡,𝑦)
||∇𝑥𝐽(𝑥𝑎𝑑𝑣 𝑡 +𝛼 ⋅ 𝜇 ⋅ 𝑔𝑡,𝑦)||1 ,
𝑥𝑎𝑑𝑣 𝑡+1 =𝑥𝑎𝑑𝑣 𝑡 +𝛼 ⋅ sign(𝑔𝑡+1),
(2)
This look-ahead process allows attack to move further
away from the local optimum, resulting in better attack
performance.
Varience Tuning Method (VT) (Wang & He, 2021).
VT performs gradient sampling in the domain of data
points in each iteration, which allows for the adjustment
of the gradient direction with variance knowledge, thereby
forming a more accurate and effective attack direction.
Prior optimization methods have primarily focused on
identifying a more optimal attack direction, while we
present the first theoretical and experimental analysis from
the perspective of gradient consistency and identify the
gradient elimination issue. To solve the existing issue, we
propose global momentum initialization to find a more
effective attack direction. We hope that our proposed
method can make up for the deficiencies of most of the
existing gradient-based attack methods and provide a new
optimization perspective for transfer attacks.
2.2. Input Transformations Attacks
Diverse Input Method (DIM) (Xie et al., 2019). DIM
performs data augmentation using random scaling and
padding operations with a certain probability to alleviate
overfitting in adversarial attacks. This strategy provides
valuable insights for enhancing transferability.
Translation-Invariant Method (TIM) (Dong et al.,
2019). TIM applies convolution transformation of the Gaus-
sian kernel 𝑊 to the gradient knowledge, resulting in a sub-
stantial enhancement of the attack performance, especially
3
J. Wang et al.
kcco
＝
g
页。
58υ
百
23
问。
0.15 .....…··
0.10
，，，··－－··、
，，，、..
． ＋ ………．．．．．．．．．．．．． 二 二· . · ~ ·，；，；，· 二e’ ι · ．．．．．．．．．．．．．．．．．．．．……· ～、~· ~· 二－ －．．．
___ .... -
r ’
0.05 卡 … ， ．． ，，
,' // ,,Jc －－古..
·' r 『、血』I .,,, " 1 /
0.00 卡 ，ξ乞， 二二、血－－ -A,; ·~··
『甸h 在h 、、
~ MI-FGSM - • - CT-MI-FGSM
• b但－ FGSM-ours CT-MI-FGSM-ours
-0.05
。 2 4 8 6
Attack Step
(a)
Convergence
Process (b)
0.35
。 0.30
()
口
0
问
{I)
」－
E申叫
0.25
。
。 0.20
口
α3
0
υ 0.15
~
口
.~ 0.10
’。crj
~
c, 0.05
0.00
........ ----------.--.. .
／、．·－』
... .. ..川 ，r................................................................ 二． ？－． ．‘函
／ ιL CT-MI-FGSM τ正－
-‘‘... ‘
‘、4
。 2 4 6 8
Convergence Distance (c)
Figure 4. Analysis of gradient consistency (cosine similarity) between iterative attacks. (a) represents the gradient
consistency before momentum accumulation; (b) represents the gradient consistency between iterations after momentum
accumulation; (c) shows the gradient similarity analysis between the 1𝑠𝑡, 10𝑡ℎ iteration and other iterations. For instance,
when the convergence distance is 2, the gradient consistency between the 1𝑠𝑡 and 3𝑟𝑑 rounds is nearly 0.3 smaller than
that between the 10𝑡ℎ and 8𝑡ℎ rounds. However, with our approach, the difference is less than 0.1. The reduced difference
suggests that the degree of consistency between the gradients in the 1𝑠𝑡 round and those in the other rounds is very similar
to the consistency between the gradients in the 10𝑡ℎ round and those in the other rounds. This implies a more adequate
convergence.
against adversarial-trained models.
𝑥𝑎𝑑𝑣 𝑡+1 =𝑥𝑎𝑑𝑣 𝑡 +𝛼 ⋅ sign(𝑊 ⋅ ∇𝑥𝐽(𝐷(𝑥𝑎𝑑𝑣 𝑡 ),𝑦)).
Scale-Invariant Method (SIM) (Lin et al., 2020). SIM
exploits the scaling invariance of the image and fuses
the gradient knowledge of scaled images to improve the
transferability. The new optimization objective after scaling
is:
argmax
𝑥𝑎𝑑𝑣
1
𝑛
𝑛∑
𝑖=0
𝐽(𝑆𝑖(𝑥𝑎𝑑𝑣),𝑦),
where scaling factor 𝑆𝑖(𝑥)= 𝑥 2𝑖 and 𝑛 is the scale number. (Lin et al., 2020) propose Composite Transformation
(CT) obtained by combining DIM, TIM, SIM can be one
of the most strongest input transformation methods. Our
proposed approach, global momentum initialization, can be
easily integrated with all input transformation methods.
2.3. Advanced Adversarial Defense
Many defense methods have been proposed in order to
suppress the aggressiveness of adversarial examples against
neural networks. The mainstream of adversarial defenses is
divided into adversarial training as well as adversarial ex-
ample preprocessing. Adversarial training methods (Good-
fellow et al., 2015; Kurakin et al., 2017; Madry et al.,
2018) enhance the training data by adversarial examples,
thereby refining the model decision boundaries to improve
adversarial robustness. The adversarial example prepro-
cessing method focuses on purifying the perturbations of
adversarial examples as much as possible by some data
enhancement means (Guo et al., 2018; Cohen et al., 2019),
e.g. compression or smoothing.
```

## 原文图表

![fig2-step-size.png · PDF 第 3 页](assets/fig2-step-size.png)
![fig3-attack-visualization.png · PDF 第 3 页](assets/fig3-attack-visualization.png)
![page-03-image-01.png · PDF 第 3 页](assets/page-03-image-01.png)
![page-03-image-02.png · PDF 第 3 页](assets/page-03-image-02.png)
![page-03-image-03.png · PDF 第 3 页](assets/page-03-image-03.png)
![page-03-image-04.png · PDF 第 3 页](assets/page-03-image-04.png)
![page-03-image-05.png · PDF 第 3 页](assets/page-03-image-05.png)
![page-03-image-06.png · PDF 第 3 页](assets/page-03-image-06.png)
![page-03-image-07.png · PDF 第 3 页](assets/page-03-image-07.png)

<!-- pdf-extraction:end -->
