---
type: Gradient-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-08T14:00:38+00:00'
paper_title: Boosting the transferability of adversarial attacks with global momentum initialization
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
Given the original image 𝑥𝑐𝑙𝑒𝑎𝑛 and the corresponding label 𝑦, the
adversary has to find the perturbation 𝛿 to generate adversarial exam-
ples 𝑥𝑎𝑑𝑣 to fool the model. To ensure the imperceptibility of the attack,
Expert Systems With Applications 255 (2024) 124757
3
J. Wang et al.
Fig. 4. Analysis of gradient consistency (cosine similarity) between iterative attacks. (a) represents the gradient consistency before momentum accumulation; (b) represents the
gradient consistency between iterations after momentum accumulation; (c) shows the gradient similarity analysis between the 1st, 10th iteration and other iterations. For instance,
when the convergence distance is 2, the gradient consistency between the 1st and 3rd rounds is nearly 0.3 smaller than that between the 10th and 8th rounds. However, with
our approach, the difference is less than 0.1. The reduced difference suggests that the degree of consistency between the gradients in the 1st round and those in the other rounds
is very similar to the consistency between the gradients in the 10th round and those in the other rounds. This implies a more adequate convergence.
we guarantee ‖𝑥𝑐𝑙𝑒𝑎𝑛 − 𝑥𝑎𝑑𝑣‖∞ ≤ 𝜖. Assume that 𝑓 (𝑥𝑎𝑑𝑣) represents the
output of the model with input 𝑥 and the attack is to maximize the
loss 𝐽 (𝑓 (𝑥𝑎𝑑𝑣),𝑦) (e.g. the cross-entropy loss or margin loss Carlini &
Wagner, 2017), so the attack goal can be described as:
argmax
𝑥𝑎𝑑𝑣
(𝐽 (𝑓 (𝑥𝑎𝑑𝑣),𝑦)), 𝑠.𝑡.‖𝑥𝑐𝑙𝑒𝑎𝑛 − 𝑥𝑎𝑑𝑣‖∞ ≤ 𝜖.
3.1. Gradient elimination
Among the existing gradient optimization methods, MI-FGSM is
considered an important baseline. This method improves attack per-
formance by introducing momentum to help accumulate gradients,
resulting in more consistent attack directions. Despite the benefits of
momentum in enabling the attack to escape from a local optimum,
a pertinent question arises as to whether early gradient attacks may
have suboptimal attack performance due to a lack of momentum accu-
mulation, given that momentum accumulation is a time-series process.
Since most optimization-based methods build upon the momentum of
MI-FGSM, our analysis revolves around MI-FGSM, and can be extended
to other optimization methods such as NI-FGSM. To delve deeper into
the aforementioned issue, we leverage gradient consistency, i.e., the
degree of gradient similarity during the attack, to investigate the cor-
relation between attack gradient and attack optimization objective. We
first develop a corollary of the numerical and theoretical relationship
among different gradients.
Assuming that the gradient knowledge obtained in the first round
of attack is 𝑔1, then the direction of the first round of attack is sign(𝑔1),
and the resulting difference of loss is:
𝛥𝐽1 = 𝐽 (𝑓 (𝑥 + 𝛼 ⋅ sign(𝑔1)),𝑦) − 𝐽 (𝑓 (𝑥),𝑦). (3)
Since the step size 𝛼 is very small with respect to 𝑥, we can treat
𝛼 ⋅ sign(𝑔1) as a minimal value, i.e. 𝛼 ⋅ sign(𝑔1) → 0. From the Taylor
expansion we can know:
𝑓 (𝑥 + 𝛼 ⋅ sign(𝑔1)) = 𝑓 (𝑥) + 𝛼 ⋅ sign(𝑔1) ⋅ 𝜕𝑓 𝜕𝑥 + 𝑂(𝛼2). (4)
For simplicity, we denote 𝛼 ⋅ sign(𝑔1) ⋅ 𝜕𝑓 𝜕𝑥 + 𝑂(𝛼2) as 𝑃 (𝑥). By substituting
Eq. (4) into Eq. (3) and utilizing the Taylor expansion again, we can
obtain:
𝐽 (𝑓 (𝑥),𝑦) = 𝐽 (𝑓 (𝑥 + 𝛼 ⋅ sign(𝑔1)) − 𝑃 (𝑥),𝑦)
= 𝐽 (𝑓 (𝑥 + 𝛼 ⋅ sign(𝑔1)),𝑦)
− 𝑃 (𝑥) ⋅ 𝜕𝐽 𝜕𝑓 + 𝑂(𝑃 2(𝑥)).
(5)
Combining Eqs. (4) and (5), since (𝑔1 ≠ 0), we can get:
𝛥𝐽1 = 𝑃 (𝑥) ⋅ 𝜕𝐽 𝜕𝑓 = (𝛼 ⋅ sign(𝑔1) ⋅ 𝜕𝑓 𝜕𝑥 + 𝑂(𝛼2)) ⋅ 𝜕𝐽 𝜕𝑓
= 𝛼 ⋅ sign(𝑔1) ⋅ 𝑔1 ≈ sign(𝑔1) ⋅ sign(𝑔1) > 0 (𝑔1 ≠ 0).
(6)
Eq. (6) shows that when the first round gradient is attached to the
input 𝑥, the loss change 𝛥𝐽1 > 0, consistent with the fact that the loss
increases during the attack process. Similarly, 𝛥𝐽𝑛 denotes that if the
gradient of the 𝑛𝑡ℎ iteration is applied to input 𝑥, the difference of
loss changes to 𝛥𝐽𝑛 ≈ sign(𝑔1) ⋅ sign(𝑔𝑛). In this context, the input 𝑥
can be an adversarial example derived from any iteration, so we can
test the consistency between gradients of any two rounds to predict
the change in loss. In conjunction with the optimization objective, a
more effective attack is one that gains greater losses with other rounds.
Therefore, to improve attack performance, we should ensure relatively
higher gradient consistency.
Based on the above theoretical analysis, we further explore the
consistency of gradients under momentum from an experimental per-
spective. As shown in Fig. 4(a), the cosine similarity among gradients
prior to momentum convergence is nearly zero, meaning that there
is a large randomness in attack directions. We argue that the low
similarity and high randomness during the attack are the key factors
in the overfitting of I-FGSM (Kurakin et al., 2018). On the other hand,
Fig. 4(b) illustrates the gradient consistency of different rounds during
the attack after the momentum accumulation, and it can be observed
that after a few rounds of forward gradient convergence, the gradient
consistency rapidly improves and reaches stability. This indicates that
the momentum indeed helps the attack gradients reach more common
directions, thus improving the attack performance. Simultaneously,
when combined with existing data enhancement method CT (Lin et al.,
2020), the attack can explore better attack directions with higher attack
consistency and attack performance.
However, there still exists inherent flaws in the current method-
ology. On the one hand, the time-series nature of the momentum
convergence may lead to different accuracy of the information carried
by the momentum at different time series. On the other hand, the
accumulation of momentum within a very small data distribution is not
conducive to finding a better global momentum and is more susceptible
to overfitting. As Fig. 4(b) depicts, although momentum can acceler-
ate the gradient to reach consistency, there remains a convergence
process, which to a certain extent inhibits the attack performance
improvement. We define this phenomenon where the gradient does
not converge enough resulting in a less consistent attack direction as
gradient elimination.
To fully explore this phenomenon, in addition to exploring neigh-
boring gradient relations, we further investigate gradient consistency
relations where there exists the same convergence distance. As shown
in Fig. 4(c), with the same convergence distance guaranteed, the for-
ward unconverged gradient (e.g. the 1st round) is significantly less
consistent with the other rounds compared to the backward converged
gradient (e.g. the 10th round). This also suggests that the validity of
the gradient knowledge is different for different rounds and that the
validity is affected by momentum convergence, again confirming the
phenomenon of gradient elimination.
Expert Systems With Applications 255 (2024) 124757
4
J. Wang et al.
Algorithm 1 Framework of GI-MI-FGSM
Input: A classifier 𝑓 with fixed parameters 𝜃 and loss function 𝐽,
number of iterations 𝑇 , maximum perturbation 𝜖, input images 𝑥,
Pre-convergence Iterations 𝑃 ; Global Search Factor 𝑆
Output: An adversarial example 𝑥𝑎𝑑𝑣;
𝑔0 = 0; 𝑥𝑎𝑑𝑣 0 = 𝑥; 𝛼 = 𝜖 𝑇
for 𝑡 = 0 to 𝑃 − 1 do
𝑔𝑡+1 = 𝜇 ⋅ 𝑔𝑡 +
∇𝑥𝐽 (𝑥𝑎𝑑𝑣 𝑡 ,𝑦)
||∇𝑥𝐽 (𝑥𝑎𝑑𝑣 𝑡 ,𝑦)||1
𝑥𝑎𝑑𝑣 𝑡+1 = Clip(𝑥𝑎𝑑𝑣 𝑡 + 𝑆 ⋅ 𝛼 ⋅ sign(𝑔𝑡+1))
end for
Set global momentum initialization 𝑔0 = 𝑔𝑃
for 𝑡 = 0 to 𝑇 − 1 do
𝑔𝑡+1 = 𝜇 ⋅ 𝑔𝑡 +
∇𝑥𝐽 (𝑥𝑎𝑑𝑣 𝑡 ,𝑦)
||∇𝑥𝐽 (𝑥𝑎𝑑𝑣 𝑡 ,𝑦)||1
𝑥𝑎𝑑𝑣 𝑡+1 = Clip(𝑥𝑎𝑑𝑣 𝑡 + 𝛼 ⋅ sign(𝑔𝑡+1))
end for
𝑥𝑎𝑑𝑣 = 𝑥𝑎𝑑𝑣 𝑇
return 𝑥𝑎𝑑𝑣
3.2. Global momentum initialization
To address the challenge of gradient elimination, we introduce
a pre-convergence attack strategy aimed at facilitating a more rapid
convergence, thereby enhancing the effectiveness of the attack. Fur-
thermore, we incorporate a global search mechanism during the pre-
convergence phase to overcome the limitations associated with conven-
tional iterative methods that generate gradients within a confined data
distribution.
Specifically, our strategy involves pre-converging the momentum
prior to the formal iterative attack, without exerting any substantive
impact on the image through this process. We initiate 𝑃 rounds of
momentum exploration, using the obtained momentum knowledge as
the initialized momentum. By means of this pre-convergence, we are
able to substantially suppress the gradient elimination phenomenon. As
shown in Figs. 4(b) and 4(c), the consistency of the forward gradient
after pre-convergence is substantially improved, and the difference in
gradient consistency between the forward unconverged and backward
converged gradients and other rounds of gradients is significantly
reduced.
Additionally, traditional iterative attacks use a small step size,
causing the generated images after each round to be in a similar
data distribution. This restricts the attack from exploring decision
boundaries over a wider data range, making it more prone to getting
stuck in local optimal solutions. Gao, Zhang, Song, Liu, and Shen
(2020) propose to scale up the step size, but this approach will have a
direct impact on the images and easily cause overfitting of the attack.
To address this issue, we add a global search factor to the pre-
convergence process, i.e., we amplify the exploration step size during
pre-convergence to help form a more global direction of initialized
momentum. Namely, we perform gradient pre-convergence by:
𝑔𝑡+1 = 𝜇 ⋅ 𝑔𝑡 +
∇𝑥𝐽 (𝑥𝑎𝑑𝑣 𝑡 ,𝑦)
‖∇𝑥𝐽 (𝑥𝑎𝑑𝑣 𝑡 ,𝑦)‖1 ,
𝑥𝑎𝑑𝑣 𝑡+1 = Clip(𝑥𝑎𝑑𝑣 𝑡 + 𝑆 ⋅ 𝛼 ⋅ sign(𝑔𝑡+1)),
where 𝑆 represents our global search factor and Clip(⋅) operation
ensures the 𝑙∞ constraint. The procedure of the attack based on global
momentum initialization can be summarized as Algorithm 1.
To further illustrate the efficacy of global momentum initialization
in mitigating gradient elimination, we visualize the attack process in
Fig. 3 for different methods. Since the direction of the attack gets
progressively closer to the decision boundary during the optimization,
traditional iterative methods may easily suffer from gradient elimina-
tion in the forward unconverged attack, i.e., they can only get closer
to the decision boundary by a minor distance. For this reason, with
the exploration of pre-attack and global momentum initialization, the
attack strategy can search for a better attack direction in advance and
ensure the consistency of the attack process to successfully cross the
decision boundary.
```

## 原文图表

![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)

<!-- pdf-extraction:end -->
