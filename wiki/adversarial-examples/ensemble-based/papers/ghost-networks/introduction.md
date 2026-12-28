---
type: Ensemble-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Learning Transferable Adversarial Examples via Ghost Networks
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1812.03413v3
  title: Learning Transferable Adversarial Examples via Ghost Networks
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Introduction
In recent years, Convolutional Neural Networks (CNNs)
have greatly advanced performance in various vision tasks,
including image recognition (He et al. 2016b; Krizhevsky,
Sutskever, and Hinton 2012; Simonyan and Zisserman
2015), object detection (Ren et al. 2015; Girshick 2015),
and semantic segmentation (Chen et al. 2018), etc.. How-
ever, it has been observed (Szegedy et al. 2014; Goodfellow,
Shlens, and Szegedy 2015) that adding human impercepti-
ble perturbations to input image can cause CNNs to make
incorrect predictions even if the original image can be cor-
rectly classiﬁed. These intentionally generated images are
usually called adversarial examples (Goodfellow, Shlens,
and Szegedy 2015; Kurakin, Goodfellow, and Bengio 2017a;
Copyright c© 2020, Association for the Advancement of Artiﬁcial
Intelligence (www.aaai.org). All rights reserved.
Angora: 91%
Base Network
Angora : 82%
Angora: 91% Strainer: 77%
M1
Ghost Networks
Generate
M2 ... MN
Weak Transferbility
Strong Transferbility
Figure 1: An illustration of the capacity of the proposed
ghost networks in learning transferable adversarial exam-
ples. The base model is ResNet-50, which is used to gen-
erate adversarial examples and to generate ghost networks.
The evaluation is done on Inception v3.
Szegedy et al. 2014). Besides image classiﬁcation, adver-
sarial examples also exist on other tasks (Xie et al. 2017;
Bai et al. 2019; Sun et al. 2019; Tang et al. 2019; Li et al.
2019).
Two attack settings are later developed, i.e., white-box
attack and black-box attack. In white-box attack, attackers
can access the model (Carlini and Wagner 2017b; Kurakin,
Goodfellow, and Bengio 2017a). By contrast, in black-box
attack, attackers cannot access the target model. A typi-
cal solution is to generate adversarial examples with strong
transferability (transferable adversarial examples).
The transferability of adversarial examples refers to the
property that the same input can successfully attack different
models (Szegedy et al. 2014). Taking advantage of the trans-
ferability, (Papernot, McDaniel, and Goodfellow 2016) de-
velop a black-box (attackers cannot access the target model)
attack system by attacking a substitute model. (Liu et al.
2017) suggest attacking an ensemble of substitute models
could improve transferability. Based on (Liu et al. 2017) and
I-FGSM, several methods are developed to further improve
the transferability by smoothing gradient (Dong et al. 2018;
arXiv:1812.03413v3  [cs.CV]  25 Nov 2019
Zhou et al. 2018). In this work, we focus on learning trans-
ferable adversarial examples for black-box attack.
Focusing on the transferability, many attempts have been
made, such as attacking a substitute model (Papernot, Mc-
Daniel, and Goodfellow 2016) or an ensemble of multi-
ple substitute models (Liu et al. 2017; Dong et al. 2018;
Zhou et al. 2018). In particular, the ensemble-based attacks
obtain much better performance than the non-ensemble
ones, and thus have attracted many attentions. Almost all
top-ranked entries in competitions use ensemble-based at-
tacks (Kurakin et al. 2018).
However, the ensemble-based attacks suffer from expen-
sive computational overhead, making it difﬁcult to generate
transferable adversarial examples efﬁciently. First, in order
to acquire good (i.e., low test error) and diverse (i.e., con-
verge at different local minima) models, people usually inde-
pendently train them from scratch. Second, to leverage their
complementarity, existing methods adopt an intensive aggre-
gation way to fuse the outputs of those networks (e.g., log-
its). Consequently, attacking methods in competitions (like
Kurakin et al. (2018)) generally ensemble at most only ten
networks restricted by the high computational cost. How-
ever, efﬁciently attacking a huge ensemble of models is crit-
ical.
How to improve the transferability of adversarial exam-
ples without additional cost remains a challenging task.
Baluja and Fischer; Poursaeed et al.; Xiao et al. (2018; 2017;
2018) suggest that re-training networks can achieve high
transferability. Chen et al.; Bhagoji et al.; Guo, Frank, and
Weinberger (2017; 2018; 2018) propose query-based meth-
ods to attack black-box model without substitute models,
which require extensive information from the target model.
In conclusion, acquiring and integrating information from
various models to approximate the target model is the key
to achieving better transferability. However, most works are
inefﬁcient and inadequate to learn adversarial examples with
strong transferability. Our work addresses this issue.
In this paper, we propose a highly efﬁcient alternative
called Ghost Networks to address this issue. As shown in
Fig. 1, the basic principle is to generate a vast number of vir-
tual models built on a base network (a network trained from
scratch). The word “virtual” means that these networks are
not stored or trained (therefore termed as ghost networks).
Instead, they are generated by imposing erosion on certain
intermediate structures of the base network on-the-ﬂy. How-
ever, with an increasing number of models we have, a stan-
dard ensemble (Liu et al. 2017) would be problematic ow-
ing to its complexity. Accordingly, we propose Longitudi-
nal Ensemble, a speciﬁc fusion method for ghost networks,
which conducts an implicit ensemble during attack itera-
tions. Consequently, adversarial examples can be easily gen-
erated without sacriﬁcing computational efﬁciency.
To summarize, the contributions of our work are divided
into three folds: 1) Our work is the ﬁrst one to explore
network erosion to learn transferable adversarial examples,
not solely relying on multi-network ensemble. 2) We ob-
serve that the number of different networks used for en-
semble (intrinsic networks) is essential for transferability.
However, it is less necessary to train different models inde-
pendently. Ghost networks can be a competitive alternative
with extremely low complexity. 3) Ghost network is generic.
Seemingly an ensemble method for multi-model attacks, it
can also be applied to single-model attacks where only one
trained model is accessible. Furthermore, it is also compati-
ble with various network structures, attack methods, and ad-
versarial settings.
Extensive experimental results demonstrate our method
improves the transferability of adversarial examples, acting
as a computationally cheap plug-in. In particular, by repro-
ducing NeurIPS 2017 adversarial competition (Kurakin et
al. 2018), our work outperforms the No.1 attack submission
by a large margin, demonstrating its effectiveness and efﬁ-
ciency.
```

<!-- pdf-extraction:end -->
