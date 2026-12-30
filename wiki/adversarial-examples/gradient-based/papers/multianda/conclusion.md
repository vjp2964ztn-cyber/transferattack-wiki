---
type: Gradient-based
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution
  Learning
section: conclusion
resource: paper.pdf#page=8
sources:
- id: pdf
  resource: paper.pdf#page=8
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/CVPR2024/html/Fang_Strong_Transferable_Adversarial_Attacks_via_Ensembled_Asymptotically_Normal_Distribution_Learning_CVPR_2024_paper.html
  title: Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution Learning
related:
- acknowledge.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=8)

<!-- pdf-extraction:start -->

## 原文

```text
5. Conclusions and Perspectives
In this work, we present the Multiple Asymptotically Nor-
mal Distribution Attacks (MultiANDA) to generate trans-
ferable adversarial examples. Our primary goal is to ef-
ficiently approximate the posterior distribution of adver-
sarial perturbations to achieve better generalization across
unknown deep learning models. We leverage the statisti-
cal information of gradients along the optimization trajec-
tory to estimate the stationary distribution of the pertur-
bations. With this learned distribution’s aid, MultiANDA
can significantly improve the transferability of adversarial
examples to black-box target models. Extensive experi-
ments demonstrate that MultiANDA outperforms popular
and recently proposed black-box and transfer-based meth-
ods, further highlighting the insufficiency of current defense
techniques. Notably, the computational overhead of both
ANDA and MultiANDA, largely depending on the number
of batch samples during augmentation, is on par with sim-
ilar baseline methods (refer to Appendix for the computa-
tional overhead analysis). Compared to the potential risks
these algorithms might pose if misused, their computational
cost is relatively negligible. We advocate for the develop-
ment of advanced deep learning models which align better
with human visual preferences, thereby avoiding the funda-
mental defects present in modern models.
```

<!-- pdf-extraction:end -->
