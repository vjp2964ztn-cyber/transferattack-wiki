---
type: Gradient-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-08T14:00:38+00:00'
paper_title: Boosting the transferability of adversarial attacks with global momentum initialization
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1. Introduction
Deep neural networks have shown superior performance in various
tasks (Bojarski et al., 2016; He, Zhang, Ren, & Sun, 2016a; Li, Gao
et al., 2019; Wang, Wang et al., 2018), but they still exhibit high
vulnerability to adversarial examples Athalye, Carlini, and Wagner
(2018), Goodfellow, Shlens, and Szegedy (2015), Li, Li, Wang, Zhang
and Gong (2019) and Szegedy et al. (2014), which makes the model
lose its original performance by adding some imperceptible pertur-
bations. Moreover, adversarial examples exhibit transferability across
models (Huang, Chen, Chen, Wang, & Zhang, 2023; Papernot et al.,
2017; Wu et al., 2024), meaning adversarial examples crafted to fool
one model can deceive other models, making it feasible to perform
practical black-box attacks (Kurakin, Goodfellow, & Bengio, 2018),
and the attack process is shown in Fig. 1. Hence, gaining a deeper
∗ Corresponding author at: Shanghai Key Lab of Intelligent Information Processing, School of Computer Science, Fudan University, Shanghai 200433, China,
Shanghai Engineering Research Center of AI & Robotics, Academy for Engineering & Technology, Fudan University, Shanghai 200433, China, and Engineering
Research Center of Robotics, Ministry of Education, Academy for Engineering & Technology, Fudan University, Shanghai 200433, China.
E-mail addresses: jiafengwang21@m.fudan.edu.cn (J. Wang), zhaoyuchen20@fudan.edu.cn (Z. Chen), kxjiang22@m.fudan.edu.cn (K. Jiang),
dkyang20@fudan.edu.cn (D. Yang), lyhong22@m.fudan.edu.cn (L. Hong), pxguo21@m.fudan.edu.cn (P. Guo), hjguo22@m.fudan.edu.cn (H. Guo),
wqzhang@fudan.edu.cn (W. Zhang).
1 Equal contribution.
understanding of the generation of adversarial examples with high
transferability is essential to enhance model robustness.
Among the existing attack methods, the white-box attack strategy
guarantees excellent attack performance by directly obtaining infor-
mation about the target model but struggles to achieve high transfer
attack performance, especially for models with defense mechanisms.
To tackle this challenge, a series of methods have also been proposed
to improve transferability for more practical black-box attacks. These
methods can be mainly divided into three groups: gradient optimiza-
tion (Dong, Liao, Pang, Hu, & Zhu, 2017; Lin, Song, He, Wang, &
Hopcroft, 2020; Long, Tao, LI, Lei, & Zhang, 2024; Wang & He, 2021),
data augmentation (Dong, Pang, Su, & Zhu, 2019; Wang, He, Wang, &
He, 2021; Xie et al., 2019), and model augmentation (Liu, Chen, Liu,
& Song, 2017). Furthermore, in most scenarios, integrating multiple
attack methods can lead to improved attack performance.
https://doi.org/10.1016/j.eswa.2024.124757
Received 20 December 2023; Received in revised form 20 May 2024; Accepted 8 July 2024
Expert Systems With Applications 255 (2024) 124757
Available online 14 July 2024
0957-4174/© 2024 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.
J. Wang et al.
Fig. 1. Pipeline of the generation and transfer process of adversarial examples. The module on the left illustrates example generation utilizing the surrogate model for 𝑇 iterative
attacks, while the module on the right delineates the transfer of the generated adversarial examples into the black-box model.
Considering the aforementioned three attack perspectives, gradi-
ent optimization methods tend to be the most commonly used strat-
egy. From the standpoint of optimization, the introduction of momen-
tum (Polyak, 1964) facilitates the accumulation of the attack gradient
in the previous direction, achieving higher attack consistency to move
the attack direction away from local optima. Most existing optimization
methods, such as MI-FGSM (Dong et al., 2017), NI-FGSM (Lin et al.,
2020), and VT (Wang & He, 2021), are built upon the momentum.
Therefore, we concentrate our analysis on momentum, phenomena of
which remain prevalent in most circumstances. Although momentum
can improve the effectiveness of attacks, we discover the gradient
elimination phenomenon still exists during the forward attack process,
i.e. the momentum fails to fully converge during the first few iterations
leading to inaccurate attack directions, which may inhibit the trans-
ferability. Simultaneously, traditional iterative attacks (e.g. MI-FGSM,
NI-FGSM) limit the optimization of generated adversarial examples
within a very limited data distribution by using a small step size,
increasing the likelihood of the attacks converging to local optima.
Besides, a direct scaling of the step size may cause the attack easily
falling into overfitting, as shown in Fig. 2(a).
To tackle the aforementioned challenges, our study commences
by validating the association between gradient consistency and at-
tack efficacy and scrutinizes the phenomenon of gradient elimination.
We subsequently propose global momentum initialization to suppress
gradient elimination and locate better global optimum over a larger
data distribution during pre-convergence. Concretely, we undertake
gradient pre-convergence in advance of the attack process to expedite
momentum convergence, thus suppressing gradient elimination. Be-
sides, we employ global search in the pre-convergence phase to help the
initial momentum converge in a more effective direction. The generated
adversarial examples under different methods are shown in Fig. 2(b).
We visualize the attack process in Fig. 3 for our method as well as the
conventional method. The experimental outcomes demonstrate that our
method yields a noteworthy improvement in the attack success rate,
even against advanced defense mechanisms, exhibiting a 6.4% increase
in success rate over the current state-of-the-art method. Eventually, our
approach attains an average attack success rate of 95.4%. In summary,
the main contributions are as follows:
∙ We verify the relationship between gradient consistency and at-
tack performance from both theoretical and experimental perspectives.
Based on the proposed gradient consistency, we determine the gradient
elimination problem in the current attack methods.
∙ To suppress gradient elimination, we use pre-converg-ence as
well as global search to improve gradient consistency. Further, we
propose Global Momentum Initialization (GI), a novel and efficient
attack algorithm, to help the attack find the global optimum.
∙ Our method can be seamlessly combined with any existing
gradient-based attack method. Empirical experiments show that our
method can significantly outperform existing state-of-the-art methods
across diverse attack settings. Moreover, in addition to the image
attack, our method be generalized to video attacks which have higher
dimension.
The rest of the paper is organized as follows: In Section 2, we
first provide an overview of gradient optimization and input trans-
formation attack strategies, followed by a brief review of the main
defense mechanisms. Section 3 delves into the notion of gradient
consistency, based on which we further elucidate the importance of
global momentum initialization (a priori momentum knowledge) in
improving the efficiency of attacks. We also introduce our new strategy
and provide the corresponding algorithmic framework. In Section 4, we
present experimental results of black-box attacks in different settings.
The experimental results of the attacks are presented for single model,
multi-model, advanced defense methods, cross-structure model, and
video model. To further analyze our approach, we conduct an ablation
study and analyze the experimental results accordingly. Finally, in
Section 5, we summarize our study and discuss the impact.
```

<!-- pdf-extraction:end -->
