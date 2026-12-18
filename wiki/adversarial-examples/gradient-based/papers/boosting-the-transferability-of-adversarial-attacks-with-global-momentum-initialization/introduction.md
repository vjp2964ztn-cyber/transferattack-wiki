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
Deep neural networks have shown superior performance
in various tasks (He et al., 2016a; Li et al., 2019a; Bojarski
et al., 2016; Wang et al., 2018a), but they still exhibit high
vulnerability to adversarial examples (Goodfellow et al.,
2015; Szegedy et al., 2014; Athalye et al., 2018; Li et al.,
2019b), which makes the model lose its original perfor-
mance by adding some imperceptible perturbations. More-
over, adversarial examples exhibit transferability across
models (Wu et al., 2024; Papernot et al., 2017; Huang
et al., 2023), meaning adversarial examples crafted to fool
one model can deceive other models, making it feasible to
perform practical black-box attacks (Kurakin et al., 2018),
and the attack process is shown in Figure 1. Hence, gaining
a deeper understanding of the generation of adversarial
examples with high transferability is essential to enhance
model robustness.
Among the existing attack methods, the white-box at-
tack strategy guarantees excellent attack performance by
directly obtaining information about the target model but
struggles to achieve high transfer attack performance, espe-
cially for models with defense mechanisms. To tackle this
∗Corresponding author.
Email addresses: jiafengwang21@m.fudan.edu.cn
( Jiafeng Wang); zhaoyuchen20@fudan.edu.cn
( Zhaoyu Chen); kxjiang22@m.fudan.edu.cn
( Kaixun Jiang); dkyang20@fudan.edu.cn (
Dingkang Yang); lyhong22@m.fudan.edu.cn (
Lingyi Hong); pxguo21@m.fudan.edu.cn ( Pinxue
Guo); hjguo22@m.fudan.edu.cn ( Haijing Guo);
wqzhang@fudan.edu.cn ( Wenqiang Zhang)
1Equal contribution.
challenge, a series of methods have also been proposed to
improve transferability for more practical black-box attacks.
These methods can be mainly divided into three groups:
gradient optimization (Long et al., 2024; Dong et al., 2017;
Lin et al., 2020; Wang & He, 2021), data augmentation (Xie
et al., 2019; Dong et al., 2019; Wang et al., 2021a), and
model augmentation (Liu et al., 2017). Furthermore, in most
scenarios, integrating multiple attack methods can lead to
improved attack performance.
Considering the aforementioned three attack perspec-
tives, gradient optimization methods tend to be the most
commonly used strategy. From the standpoint of optimiza-
tion, the introduction of momentum (Polyak, 1964) fa-
cilitates the accumulation of the attack gradient in the
previous direction, achieving higher attack consistency to
move the attack direction away from local optima. Most
existing optimization methods, such as MI-FGSM (Dong
et al., 2017), NI-FGSM (Lin et al., 2020), and VT (Wang
& He, 2021), are built upon the momentum. Therefore,
we concentrate our analysis on momentum, phenomena of
which remain prevalent in most circumstances. Although
momentum can improve the effectiveness of attacks, we
discover the gradient elimination phenomenon still exists
during the forward attack process, i.e. the momentum fails
to fully converge during the first few iterations leading to
inaccurate attack directions, which may inhibit the trans-
ferability. Simultaneously, traditional iterative attacks (e.g.
MI-FGSM, NI-FGSM) limit the optimization of generated
adversarial examples within a very limited data distribution
by using a small step size, increasing the likelihood of the
attacks converging to local optima. Besides, a direct scaling
arXiv:2211.11236v3  [cs.CV]  16 Jul 2024
J. Wang et al.
Example Generation Transfer Attack
Input Adversarial Example Surrogate Model Black-box Model
Wrong
Prediction
T steps
Forward
Backward
Forward
Figure 1. Pipeline of the generation and transfer process of adversarial examples. The module on the left illustrates example
generation utilizing the surrogate model for 𝑇 iterative attacks, while the module on the right delineates the transfer of the
generated adversarial examples into the black-box model.
of the step size may cause the attack easily falling into
overfitting, as shown in Figure 2a.
To tackle the aforementioned challenges, our study com-
mences by validating the association between gradient con-
sistency and attack efficacy and scrutinizes the phenomenon
of gradient elimination. We subsequently propose global
momentum initialization to suppress gradient elimination
and locate better global optimum over a larger data distri-
bution during pre-convergence. Concretely, we undertake
gradient pre-convergence in advance of the attack process to
expedite momentum convergence, thus suppressing gradient
elimination. Besides, we employ global search in the pre-
convergence phase to help the initial momentum converge
in a more effective direction. The generated adversarial
examples under different methods are shown in Figure 2b.
We visualize the attack process in Figure 3 for our method
as well as the conventional method. The experimental out-
comes demonstrate that our method yields a noteworthy im-
provement in the attack success rate, even against advanced
defense mechanisms, exhibiting a 6.4% increase in success
rate over the current state-of-the-art method. Eventually, our
approach attains an average attack success rate of 95.4%. In
summary, the main contributions are as follows:
∙ We verify the relationship between gradient consis-
tency and attack performance from both theoretical and
experimental perspectives. Based on the proposed gradient
consistency, we determine the gradient elimination problem
in the current attack methods.
∙ To suppress gradient elimination, we use pre-converg-
ence as well as global search to improve gradient consis-
tency. Further, we propose Global Momentum Initialization
(GI), a novel and efficient attack algorithm, to help the
attack find the global optimum.
∙ Our method can be seamlessly combined with any ex-
isting gradient-based attack method. Empirical experiments
show that our method can significantly outperform exist-
ing state-of-the-art methods across diverse attack settings.
Moreover, in addition to the image attack, our method be
generalized to video attacks which have higher dimension.
The rest of the paper is organized as follows: In Sec-
tion 2, we first provide an overview of gradient optimization
and input transformation attack strategies, followed by a
brief review of the main defense mechanisms. Section 3
delves into the notion of gradient consistency, based on
which we further elucidate the importance of global mo-
mentum initialization (a priori momentum knowledge) in
improving the efficiency of attacks. We also introduce our
new strategy and provide the corresponding algorithmic
framework. In Section 4, we present experimental results
of black-box attacks in different settings. The experimental
results of the attacks are presented for single model, multi-
model, advanced defense methods, cross-structure model,
and video model. To further analyse our approach, we
conduct an ablation study and analyse the experimental
results accordingly. Finally, in Section 5, we summarise our
study and discuss the impact.
```

## 原文图表

![fig1-pipeline.png · PDF 第 2 页](assets/fig1-pipeline.png)

<!-- pdf-extraction:end -->
