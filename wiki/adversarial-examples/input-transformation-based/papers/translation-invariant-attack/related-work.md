---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T08:07:51+00:00'
paper_title: Evading Defenses to Transferable Adversarial Examples by Translation-Invariant Attacks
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
Adversarial examples. Deep neural networks have been
shown to be vulnerable to adversarial examples ﬁrst in the
visual domain [33]. Then several methods are proposed to
generate adversarial examples for the purpose of high suc-
cess rates and minimal size of perturbations [10, 15, 5].
They also exist in the physical world [15, 8, 2]. Although
adversarial examples are recently crafted for many other do-
mains, we focus on image classiﬁcation tasks in this paper.
Black-box attacks. Black-box adversaries have no ac-
cess to the model parameters or gradients. The transfer-
ability [19] of adversarial examples can be used to attack a
black-box model. Several methods [7, 38] have been pro-
posed to improve the transferability, which enable power-
ful black-box attacks. Besides the transfer-based black-box
attacks, there is another line of work that performs attacks
based on adaptive queries. For example, Papernot et al. [25]
use queries to distill the knowledge of the target model and
train a surrogate model. They therefore turn the black-
box attacks to the white-box attacks. Recent methods use
queries to estimate the gradient or the decision boundary of
the black-box model [6, 4] to generate adversarial examples.
2
However, these methods usually require a large number of
queries, which is impractical in real-world applications. In
this paper, we resort to transfer-based black-box attacks.
Attacks for an ensemble of examples. An adversarial
perturbation can be generated for an ensemble of legitimate
examples. In [22], the universal perturbations are generated
for the entire data distribution, which can fool the models on
most of natural images. In [2], the adversarial perturbation
is optimized over a distribution of transformations, which
is similar to our method. The major difference between the
method in [2] and ours is three-fold. First, we want to gen-
erate transferable adversarial examples against the defense
models, while the authors in [2] propose to synthesize ro-
bust adversarial examples in the physical world. Second,
we only use the translation operation, while they use a lot
of transformations such as rotation, translation, addition of
noise, etc. Third, we develop an efﬁcient algorithm for op-
timization that only needs to calculate the gradient for the
untranslated image, while they calculate the gradients for a
batch of transformed images by sampling.
Defend against adversarial attacks. A large variety of
methods have been proposed to increase the robustness of
deep learning models. Besides directly making the models
produce correct predictions for adversarial examples, some
methods attempt to detect them instead [21, 23]. How-
ever, most of the non-certiﬁed defenses demonstrate the
robustness by causing obfuscated gradients, which can be
successfully circumvented by new attacks [1]. Although
these defenses are not robust in the white-box setting, some
of them [34, 18, 37, 11] empirically show the resistance
against transferable adversarial examples in the black-box
setting. In this paper, we focus on generating more transfer-
able adversarial examples against these defenses.
```

<!-- pdf-extraction:end -->
