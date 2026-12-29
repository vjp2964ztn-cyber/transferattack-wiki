---
type: Gradient-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Staircase Sign Method for Boosting Adversarial Attacks
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2104.09722v2
  title: Staircase Sign Method for Boosting Adversarial Attacks
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Works
2.1. Transfer-based Black-box Attacks
Unlike white-box attacks, black-box attacks cannot ob-
tain the gradient or parameters of the victim model. Al-
though query-based black-box attacks [1, 4, 16] can be ap-
plied in this manner, a large number of queries is computa-
tionally expensive. Thus, we resort to the transferability of
adversarial examples in this paper.
For non-targeted attacks, Goodfellow et al. [12] quantify
the gradient by the sign function and propose single-step
FGSM with the step size equal to maximum perturbation.
However, perturbing images with single-step attacks usu-
ally cannot get a high success rate on the white-box model.
Therefore, Kurakin et al. [21] propose I-FGSM which ap-
plies FGSM multiple times with a small step size. Consid-
ering that iterative methods usually sacriﬁce transferability
to improve the white-box performance, Dong et al. [5] in-
tegrate momentum term into the iterative process to avoid
adversarial examples falling into local optimum. Xie et
al. [49] apply random transformations to the input images to
alleviate the overﬁtting problem. Wu et al. [46] explore the
security weakness of skip connections [14] to boost adver-
sarial attacks. To effectively evade defenses, Dong et al. [6]
propose a translation-invariant attack method to smooth the
perturbation. Lin et al. [24] adapt Nesterov accelerated gra-
dient and leverage scale-invariant property of DNNs to opti-
mize the perturbations. Nasser et al. [32] train cross-domain
generators by using different training data distribution. Gao
et al. [10] craft patch-wise noise to further increase the suc-
cess rate of adversarial examples. Zhang et al. [52] propose
a Beyond ImageNet Attack, i.e., with only the knowledge
of the ImageNet domain, to investigate the transferability
towards black-box domains.
However, targeted attacks are more challenging which
need to guide the victim model to predict a speciﬁc target
class with high conﬁdence rather than just cause misclas-
siﬁcation. In this setting, Li et al. [22] replace the cross-
entropy loss with Poincar´e distance and introduce triple loss
to make adversarial examples close to the target label. Gao
et al. [11] extend non-targeted [10] to targeted version and
adopt temperature term to push the adversarial examples
into the global optimal attack region of DNNs. Instead
of optimizing the output distribution with a few iterations,
Zhao et al. [54] directly maximize the target logits with
more iterations. To make the adversarial examples more
transferable, several researchers [19,35] turn to directly op-
timize intermediate features instead of output distribution.
Naseer et al. [30] train generators to match “distribution”
of the target class. Although [17, 18, 30] have achieved im-
pressive performance in this way, both training speciﬁc aux-
iliary models and generators for each target class is time-
consuming. Therefore, we resort to FGSM-based attacks in
2
sign(  ) staircase sign(  )
0
-1
1
0
-1/2
1/2
-3/2
3/2
staircase sign(   )
sign(   )
g of substitute model A
45
0










Figure 2. Sign function vs. Staircase sign function (take K = 2 for example). Left & Middle: the graph of functions. Right: illustration
of the gradient direction of the substitute model gA, black-box model gB , and the resultant update directions of sign and staircase sign
function w.r.t. gA. For sign function, each unit of the resultant direction is the same. By contrast, our method reﬂects the difference
between units, and is more close to both gA and gB .
this paper.
2.2. Defense Methods
With the development of adversarial examples, re-
searchers pay considerable attention to the robustness of
DNNs, and various defense methods are proposed to cir-
cumvent potential risks. Guo et al. [13] apply multiple input
transformations such as JPEG compression [7], total vari-
ance minimization [33] and image quilting [8] to recover
from adversarial perturbations. Theagarajan et al. [41] in-
troduce probabilistic adversarial robustness to neutralize
adversarial attacks by concentrating sample probability to
adversarial-free zones. Liao et al. [23] propose a high-level
representation guided denoiser (HGD) to suppress adversar-
ial perturbations. Xie et al. [47] mitigate adversarial effects
through random resizing and padding (R&P).
Although the above methods are efﬁcient, i.e., do not
require a time-consuming training process, the adversarial
training defense mechanism is more robust in practice. In
this ﬁeld, Madry et al. [27] adopt a natural saddle point
formulation to cover the blind spots of DNNs. Tram`er
et al. [43] introduce ensemble adversarial training which
augments training data with perturbations transferred from
other models. Xie et al. [48] impose constraints at the fea-
ture level by denoising technique. Naseer et al. [31] design
a Neural Representation Puriﬁer (NRP) model that learns to
clean adversarial perturbed images based on the automati-
cally derived supervision.
```

<!-- pdf-extraction:end -->
