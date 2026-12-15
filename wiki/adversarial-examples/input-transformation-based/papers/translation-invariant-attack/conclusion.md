---
type: Input transformation-based
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T08:07:51+00:00'
paper_title: Evading Defenses to Transferable Adversarial Examples by Translation-Invariant Attacks
section: conclusion
resource: paper.pdf#page=8
sources:
- id: pdf
  resource: paper.pdf#page=8
  title: 原始 PDF
related:
- acknowledge.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=8)

<!-- pdf-extraction:start -->

## 原文

```text
5. Conclusion
In this paper, we proposed a translation-invariant attack
method to generate adversarial examples that are less sen-
sitive to the discriminative regions of the white-box model
being attacked, and have higher transferability against the
defense models. Our method optimizes an adversarial im-
age by using a set of translated images. Based on an as-
sumption, our method is efﬁciently implemented by con-
volving the gradient with a pre-deﬁned kernel, and can be
integrated into any gradient-based attack method. We con-
ducted experiments to validate the effectiveness of the pro-
posed method. Our best attack, TI-DIM, the combination
of the proposed translation-invariant method and diverse in-
puts method [38], can fool eight state-of-the-art defenses
at an 82% success rate on average, where the adversar-
ial examples are generated against four normally trained
models. The results identify the vulnerability of the cur-
rent defenses, and thus raise security issues for the develop-
ment of more robust deep learning models. We make our
codes public at https://github.com/dongyp13/
Translation-Invariant-Attacks.
```

<!-- pdf-extraction:end -->
