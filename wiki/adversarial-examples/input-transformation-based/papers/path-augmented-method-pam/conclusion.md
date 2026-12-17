---
type: Input transformation-based
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Samples by Path-Augmented Method
section: conclusion
resource: paper.pdf#page=8
sources:
- id: pdf
  resource: paper.pdf#page=8
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2303.15735v1
  title: Improving the Transferability of Adversarial Samples by Path-Augmented Method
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
In this paper, we argue current data augmentation-based
attacks suffer from the limited and overlong augmentation
Model IncRes-v2 Res-v2 Inc-v3ens4 IncRes-v2adv
SIM 67.7 63.2 31.4 17.5
SIM+SP 68.3 64.3 32.5 18.3
SIM+paths 79.7 76.4 40.7 21.2
SIM+paths+SP (PAM) 81.2 77.5 43.4 22.4
Table 4. The attack success rates (%) against selected four black-
box models by various transfer-based attacks.
Original Image
 SIM
 SIM+SP
Figure 3. Visualization of original image and augmented images.
We fail to identify the object in the augmented image of SIM.
However, the object in the augmented image of SIM+SP is rec-
ognizable.
path. PAM proposes to augment images from multiple im-
age augmentation paths to improve the transferability of the
learned adversarial sample. However, due to the continu-
ous space of images, the possible image augmentation paths
starting from the target image are countless. In order to cope
with the efﬁciency problem, we ﬁrst select representative
path directions to construct a candidate augmentation path
pool. Then we settle the employed augmentation paths dur-
ing adversarial sample generation with greedy search. Fur-
thermore, to avoid augmenting semantics-inconsistent im-
ages, we train a Semantics Predictor, which is a lightweight
neural network, to constrain the length of each augmen-
tation path. Extensive experiments conﬁrm the superior-
ity of our approaches on generating transferable adversarial
samples against both undefended and defended models over
state-of-the-art baselines.
```

<!-- pdf-extraction:end -->
