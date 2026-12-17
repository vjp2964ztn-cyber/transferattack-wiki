---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Enhancing the Transferability via Feature-Momentum Adversarial Attack
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2204.10606v1
  title: Enhancing the Transferability via Feature-Momentum Adversarial Attack
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2 Related Works
Adversarial attack can be categorized into two classes, white-
box attack and black-box attack. Transferable adversarial at-
tack is one recent typical branch to solve black-box attack and
our method falls into this class. We brieﬂy introduce each
class of adversarial attack in the following.
White-box Adversarial Attack. In this setting, attackers can
access the model properties such as parameters and architec-
tures. Thus the attackers can craft an objective and optimize it
using the gradient back-propagation to fool the prediction of
models, e.g., [Szegedy et al., 2014; Goodfellow et al., 2015;
Kurakin et al., 2016; Carlini and Wagner, 2017]. These meth-
ods formulate adversarial attack as an optimization problem
under constraints on the distortion of perturbations. They ei-
ther use one-step or iterative steps fashion to alter the image.
Since the objective is crafted on a known model, the attack
is overﬁtted on this model, which thereby performs badly on
other models. The white-box adversarial attack is not prac-
tical for real-world applications as the attackers usually can
not know the details of models.
Transferable Adversarial Attack. In contrast to white-box
attack, transferable adversarial attack aims to improve the
transferability of adversarial attack such that it can attack dif-
ferent models without knowing the details. To date, many
methods are proposed to improve transferability. Several
works mitigate the overﬁtting phenomenon using advanced
gradients, such as utilizing momentum to update the gradi-
ents in each iteration [Dong et al., 2018], proposing Nesterov
accelerated gradient [Lin et al., 2020] and gradient variance
[Wang and He, 2021] to boost transferability. Other works
such as [Xie et al., 2019; Dong et al., 2019] increasing the di-
versity of input images to improve transferability, where the
work of [Xie et al., 2019] employed random image translation
and the work of [Dong et al., 2019] optimizing objectives on
translated images.
Note the aforementioned works focus on disturbing the
output of the model. There is another vein of works are ded-
icated to attacking the intermediate features. The work of
[Zhou et al., 2018] directly enlarged the distance between at-
tacked features and their original ones. The work of [Huang et
al., 2019] improved the transferability by increasing its per-
turbation on a pre-selected layer of the source model. The
work of [Ganeshan et al., 2019] disrupted the feature at each
layer of the network to achieve high transferability. More
recently, the work of [Wang et al., 2021] proposed feature
importance-aware attack, which provides a guidance map to
indicate important areas of the feature. The works [Dong et
al., 2018; Wang et al., 2021] are most relevant to us as the
ﬁrst work utilizes the momentum to the optimization of the
objective and the second one disturbs the feature with spe-
ciﬁc guidance. The key difference to the ﬁrst work is the fea-
ture momentum we proposed is used to improve the accuracy
of the guidance map for feature disturbance, which can be
cooperated with the momentum used in the optimization of
the objective. Compared to the work of [Wang et al., 2021]
that ﬁxes the guidance map before attack, our work proposes
a dynamic guidance map, which absorbs more knowledge in
previous iterations and thereby is more effective than other
counterparts.
```

<!-- pdf-extraction:end -->
