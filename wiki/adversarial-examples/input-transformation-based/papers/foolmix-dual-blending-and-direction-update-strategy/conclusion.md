---
type: Input transformation-based
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Foolmix: Strengthen the Transferability of Adversarial Examples by Dual-Blending and Direction
  Update Strategy'
section: conclusion
resource: paper.pdf#page=13
sources:
- id: pdf
  resource: paper.pdf#page=13
  title: 原始 PDF
related:
- acknowledge.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=13)

<!-- pdf-extraction:start -->

## 原文

```text
human-imperceptible.
V. DISCUSSION AND CONCLUSION
In response to the lack of transferability of existing attacks,
this paper proposes Foolmix, a novel adversarial attack method
divided into two parts: Part I is a novel transformation-based
attack algorithm that takes into account the input and the
gradient’s dual blending mode. Part II proposes a method
to update directions for globally moving far away from the
original boundary. It achieves cutting-edge attack success rates
not only against normally trained models but also against a
wide range of defenses.
From the experimental results, we can see that different
combinations of the number of random pixel-blocks (n) and
the number of random labels (z) produce different assault
effects. For fairness, Foolmix13 and Foolmix31 serve as
our primary evaluation targets. In the ablation experiment,
we tested more n-to-z combinations. It should be noted
that when z = 1, the label corresponding to each random
pixel-block is not identical, but random. From the extensive
evaluation results, we can observe the following phenomena:
1) Regardless of whether it’s Foolmix13 or Foolmix31, both
have superior transferable attack performance compared
with the existing state-of-the-art attackers.
2) The transferable attack performance of Foolmix31 is
better than that of Foolmix13.
3) More n and z can obtain better attack performance, but
the improvement is limited after 3-to-3.
4) Part II can effectively and auxiliary enhance the transfer-
able attack performance obtained from Part I.
We believe that these phenomena can be explained by the
following viewpoints:
A. Foolmix uses different random pixel-blocks, significantly
increasing the uncertainty and diversity of the input,
leading to a wider exploration of adversarial directions
in the multi-dimensional latent space.
B. Compared to the blending with random labels, the blend-
ing operations of multiple random pixel-blocks can better
enhance the transferable attack capability of adversarial
examples.
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
LI et al.: FOOLMIX: STRENGTHEN THE TRANSFERABILITY OF ADVERSARIAL EXAMPLES 5299
C. The blending operations of multiple random pixel-blocks
and multiple random labels can stimulate the maximal
potential of Foolmix.
D. The novel direction update method we propose can
effectively distance globally from the latent original label
area, thereby further enhancing the transferability of
adversarial examples.
Although Foolmix is a capable attacker, we prefer to use
it as a practical algorithm for evaluating model security and
```

<!-- pdf-extraction:end -->
