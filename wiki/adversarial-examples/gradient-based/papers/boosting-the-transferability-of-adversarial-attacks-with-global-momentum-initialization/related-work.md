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
2. Related work
In this section, we introduce some mainstream attack algorithms
from the perspectives of gradient optimization and input transforma-
tion. We also provide a brief overview of related advanced defense
methods.
2.1. Gradient optimization attacks
Fast Gradient Sign Method (FGSM) (Goodfellow et al., 2015).
FGSM generates an adversarial example for only one step with the aim
of maximizing the loss function:
𝑥𝑎𝑑𝑣 = 𝑥𝑐𝑙𝑒𝑎𝑛 + 𝜖 ⋅ sign(∇𝑥𝐽 (𝑥𝑐𝑙𝑒𝑎𝑛,𝑦)),
where sign(⋅) represents the sign function.
Iterative Fast Gradient Sign Method (I-FGSM) (Kurakin et al.,
2018). In contrast to FGSM, I-FGSM divides one iteration into multiple
small steps:
𝑥𝑎𝑑𝑣 𝑡+1 = 𝑥𝑎𝑑𝑣 𝑡 + 𝛼 ⋅ sign(∇𝑥𝐽 (𝑥𝑎𝑑𝑣 𝑡 ,𝑦)),
where 𝛼 = 𝜖∕𝑇 is the step size of each attack and 𝑇 is the number of
attack steps.
Momentum Iterative Fast Gradient Sign Method (MI-FGSM)
(Dong et al., 2017). Compared with white-box attacks, MI-FGSM in-
tegrates the momentum knowledge into attack to help the attack
direction jump out of the local optimum:
𝑔𝑡+1 = 𝜇 ⋅ 𝑔𝑡 +
∇𝑥𝐽 (𝑥𝑎𝑑𝑣 𝑡 ,𝑦)
‖∇𝑥𝐽 (𝑥𝑎𝑑𝑣 𝑡 ,𝑦)‖1 ,
𝑥𝑎𝑑𝑣 𝑡+1 = 𝑥𝑎𝑑𝑣 𝑡 + 𝛼 ⋅ sign(𝑔𝑡+1),
(1)
where 𝜇 is the decay factor and 𝑔0 = 0.
Expert Systems With Applications 255 (2024) 124757
2
J. Wang et al.
Fig. 2. (a) shows the effect of the transfer attack at different step sizes. scale_2 and scale_10 show the results of the attack when the step size is enlarged by two times and ten
times, respectively. (b) shows the adversarial examples under different attack methods. All the adversarial examples are generated with Inc-v3.
Fig. 3. Visualization of the attack process. CT (Lin et al., 2020) represents the
combination of three transformation methods: DIM (Xie et al., 2019), TIM (Dong et al.,
2019), SIM (Lin et al., 2020). 𝑥 represents the original data point and 𝑥𝐶𝑇 represents
the adversarial example obtained under original CT-FGSM. 𝑥𝑝𝑟𝑒 and 𝑥𝐺𝐼−𝐶𝑇 denote the
overall process of the pre-attack as well as the formal attack.
Nesterov Iterative Fast Gradient Sign Method (NI-FGSM) (Lin
et al., 2020). NI-FGSM uses Nesterov’s accelerated gradient (Nesterov,
1983) 𝑥𝑎𝑑𝑣 𝑡 + 𝛼 ⋅ 𝜇 ⋅ 𝑔𝑡 to replace 𝑥𝑎𝑑𝑣 𝑡 in Eq. (1):
𝑔𝑡+1 = 𝜇 ⋅ 𝑔𝑡 +
∇𝑥𝐽 (𝑥𝑎𝑑𝑣 𝑡 + 𝛼 ⋅ 𝜇 ⋅ 𝑔𝑡,𝑦)
‖∇𝑥𝐽 (𝑥𝑎𝑑𝑣 𝑡 + 𝛼 ⋅ 𝜇 ⋅ 𝑔𝑡,𝑦)‖1 ,
𝑥𝑎𝑑𝑣 𝑡+1 = 𝑥𝑎𝑑𝑣 𝑡 + 𝛼 ⋅ sign(𝑔𝑡+1),
(2)
This look-ahead process allows attack to move further away from the
local optimum, resulting in better attack performance.
Varience Tuning Method (VT) (Wang & He, 2021). VT performs
gradient sampling in the domain of data points in each iteration,
which allows for the adjustment of the gradient direction with vari-
ance knowledge, thereby forming a more accurate and effective attack
direction.
Prior optimization methods have primarily focused on identifying
a more optimal attack direction, while we present the first theoretical
and experimental analysis from the perspective of gradient consistency
and identify the gradient elimination issue. To solve the existing issue,
we propose global momentum initialization to find a more effective
attack direction. We hope that our proposed method can make up for
the deficiencies of most of the existing gradient-based attack methods
and provide a new optimization perspective for transfer attacks.
2.2. Input transformations attacks
Diverse Input Method (DIM) (Xie et al., 2019). DIM performs data
augmentation using random scaling and padding operations with a
certain probability to alleviate overfitting in adversarial attacks. This
strategy provides valuable insights for enhancing transferability.
Translation-Invariant Method (TIM) (Dong et al., 2019). TIM
applies convolution transformation of the Gaussian kernel 𝑊 to the
gradient knowledge, resulting in a substantial enhancement of the
attack performance, especially against adversarial-trained models.
𝑥𝑎𝑑𝑣 𝑡+1 = 𝑥𝑎𝑑𝑣 𝑡 + 𝛼 ⋅ sign(𝑊 ⋅ ∇𝑥𝐽 (𝐷(𝑥𝑎𝑑𝑣 𝑡 ),𝑦)).
Scale-Invariant Method (SIM) (Lin et al., 2020). SIM exploits the
scaling invariance of the image and fuses the gradient knowledge of
scaled images to improve the transferability. The new optimization
objective after scaling is:
argmax
𝑥𝑎𝑑𝑣
1
𝑛
𝑛∑
𝑖=0
𝐽 (𝑆𝑖(𝑥𝑎𝑑𝑣),𝑦),
where scaling factor 𝑆𝑖(𝑥) = 𝑥 2𝑖 and 𝑛 is the scale number.
Lin et al. (2020) propose Composite Transformation (CT) obtained
by combining DIM, TIM, SIM can be one of the most strongest input
transformation methods. Our proposed approach, global momentum
initialization, can be easily integrated with all input transformation
methods.
2.3. Advanced adversarial defense
Many defense methods have been proposed in order to suppress the
aggressiveness of adversarial examples against neural networks. The
mainstream of adversarial defenses is divided into adversarial train-
ing as well as adversarial example preprocessing. Adversarial training
methods (Goodfellow et al., 2015; Kurakin, Goodfellow, & Bengio,
2017; Madry et al., 2018) enhance the training data by adversar-
ial examples, thereby refining the model decision boundaries to im-
prove adversarial robustness. The adversarial example preprocessing
method focuses on purifying the perturbations of adversarial exam-
ples as much as possible by some data enhancement means (Cohen,
Rosenfeld, & Kolter, 2019; Guo, Rana, Cissé, & van der Maaten, 2018),
e.g. compression or smoothing.
```

<!-- pdf-extraction:end -->
