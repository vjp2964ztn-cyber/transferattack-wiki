---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Enhancing the Transferability via Feature-Momentum Adversarial Attack
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2204.10606v1
  title: Enhancing the Transferability via Feature-Momentum Adversarial Attack
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1 Introduction
Deep Neural Networks (DNNs) have shown impressive per-
formance in a variety of computer vision tasks, such as image
classiﬁcation [Simonyan and Zisserman, 2014], autonomous
driving [Zeng et al., 2020; Janai et al., 2020], scene parsing
[Long et al., 2015; He et al., 2017] and etc [Wang et al., 2020;
Zhang et al., 2016]. However, it has been proven that
DNNs are vulnerable to adversarial perturbations [Szegedy
et al., 2014], which are intentionally crafted and imper-
ceptible noise, yet can disrupt the model predictions. Ad-
versarial attacks have drawn increasing attentions in recent
years, as it raises severe concern in modern DNN-based
models. Meanwhile, studying adversarial attacks can also
help improve the model robustness [Goodfellow et al., 2015;
Madry et al., 2017].
∗Corresponding author
VIM
FIA
FMAA
(Ours)
Iteration 0 Iteration 5 Iteration 10 Adversarial Image
Figure 1: Visual comparison of our method (bottom row) and most
recent two state-of-the-art methods VIM [Wang and He, 2021] and
FIA [Wang et al., 2021] (top two rows). The source model is Inc-v3
and target model is Vgg-16. The left three columns show the Grad-
CAM [Selvaraju et al., 2017] of features attacked by these meth-
ods and the rightmost column is corresponding adversarial images.
We can see that our method can signiﬁcantly disturb the category-
relevant features. More examples can be found in Supplementary.
Adversarial attacks can be divided into two categories of
white-box attack and black-box attack, according to how
much knowledge is revealed to attackers. In the white-box
setting, the attackers can access the details of target mod-
els, e.g., the architecture and weight parameters [Szegedy et
al., 2014; Madry et al., 2017]. Thus the attackers can op-
timize a designed objective with respect to image and cre-
ate adversarial perturbations overﬁtted to the target model.
In contrast, the black-box attack does not require the de-
tails of the target model. One typical solution for the black-
box attack is called transferable adversarial attack, which fo-
cuses on improving the transferability of adversarial perturba-
tions, i.e., the adversarial perturbations created on one model
can attack other different models. [Papernot et al., 2016;
Yang et al., 2020]. Compared to the white-box attack, the
transferable adversarial attack is more practical in real-world
applications.
To date, many works are proposed to improve the trans-
ferability of adversarial perturbations by meticulous adap-
tation of gradient [Dong et al., 2018; Lin et al., 2020;
arXiv:2204.10606v1  [cs.CV]  22 Apr 2022
Wang and He, 2021], or employing random input transfor-
mations [Xie et al., 2019; Dong et al., 2019]. Recently,
a vein of works [Zhou et al., 2018; Huang et al., 2019;
Ganeshan et al., 2019; Wang et al., 2021] directly disturbs
the intermediate features instead of the model output, so as
to mitigate the overﬁtting effect introduced by task-speciﬁc
objectives. In general, these methods utilize a guidance map
for feature disturbance, where each value corresponds the dis-
turbing strength of corresponding feature element. Since the
feature is complex, how to effectively attack features is still
an open question.
In this work, we propose a new feature-level method called
Feature-Momentum Adversarial Attack (FMAA), which is
an iterative approach that attacks the features under dynamic
guidance based on momentum. Note that the feature contains
both category-relevant features (e.g., objects) and category-
irrelevant features (e.g., backgrounds) [He et al., 2016], and
the category-relevant feature is highly generalized across
models compared to the category-irrelevant feature [Wang et
al., 2021]. To effectively disturb the category-relevant fea-
ture, our method generates a dynamic guidance map instead
of a ﬁxed guidance map used in existing methods. The mo-
tivation is that the image is changed after each iteration, re-
sulting in an alteration of features consequently. The key idea
of our method is that we adapt the momentum formulation
into the generation of guidance map, i.e., the current guid-
ance map considers the knowledge from previous iterations.
In this way, the guidance map is more comprehensive and can
describe the category-relevant feature more precisely, leading
to a signiﬁcant improvement in transferability (See Fig. 1).
Extensive experiments are conducted on the ImageNet
dataset [Deng et al., 2009] with the comparison against seven
state-of-the-art attack methods on nine original models and
ﬁve defense models. The experiments corroborate the superi-
ority of our method, which notably outperforms others on at-
tacking original and defense models respectively. Moreover,
we conduct ablation studies on the effect of different parame-
ters regarding the feature momentum, aiming to provide more
insight for the following research.
```

## 原文图表

![fig1-visual-comparison.png · PDF 第 1 页](assets/fig1-visual-comparison.png)

<!-- pdf-extraction:end -->
