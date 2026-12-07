---
type: Input transformation-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T07:44:22+00:00'
paper_title: Frequency Domain Model Augmentation for Adversarial Attack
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
1 Introduction
In recent years, deep neural networks (DNNs) have achieved a considerable suc-
cess in the field of computer vision, e.g., image classification [15,16,55], face
recognition [40,43] and self-driving [2,34]. Nevertheless, there are still many
concerns regarding the stability of neural networks. As demonstrated in prior
works [39,12], adversarial examples which merely add human-imperceptible per-
turbations on clean images can easily fool state-of-the-art DNNs. Therefore, to
help improve the robustness of DNNs, crafting adversarial examples to cover as
many blind spots of DNNs as possible is necessary.
∗Corresponding author
arXiv:2207.05382v1  [cs.CV]  12 Jul 2022
2 Y.Long et al.
(d) Inc-v3 (e) Inc-v4 (f) Res-152 (g) IncRes-v2ens
(a) Inc-v4 (Ours) (b) Inc-v4 (SI)
 (c) Inc-v4 (Admix)
Fig. 1: Visualization of the spectrum saliency maps (average of all images) for
normally trained models Inc-v3 [38], Inc-v4 [37], Res-152[15] and defense model
IncRes-v2ens [42]. (a): the result for our transformation images (N = 5) con-
ducted in frequency domain. (b∼c): the result for scale-invariant (m1 = 5) [22]
and Admix (m1 = 5, m2 = 3) [46] transformations conducted in spatial domain.
(d∼g): the results for raw images on four different models.
In general, settings of adversarial attacks can be divided into white-box and
black-box. For the former [3,28,59,26], an adversary has access to the model,
e.g., model architecture and parameters are known. Therefore, adversarial ex-
amples can be directly crafted by the gradient (w.r.t. the input) of the victim
model, and thus achieving a high success rate. However, white-box attack is usu-
ally impracticable in real-world applications because an adversary is impossible
to obtain all information about a victim model. To overcome this limitation, a
common practice of black-box attacks [4,53,10] turns to investigate the inher-
ent cross-model transferability of adversarial examples. Typically, an adversary
crafts adversarial examples via a substitute model (a.k.a. white-box model), and
then transfers them to a victim model (a.k.a. black-box model) for attacking.
However, the gap between the substitute model and the victim model is
usually large, which manifests as the low transferability of adversarial examples.
Although attacking diverse models simultaneously can boost the transferability,
collecting a large number of diverse models is difficult and training a model from
scratch is also time-consuming. To tackle this issue, model augmentation [22] is
proposed. In particular, typical model augmentation approaches [53,5,22] aim to
simulate diverse models by applying loss-preserving transformations to inputs.
Yet, all of existing works investigate relationships of different models in spatial
domain, which may overlook the essential differences between them.
To better uncover the differences among models, we introduce the spectrum
saliency map (see Sec. 3.2) from a frequency domain perspective since represen-
Frequency Domain Model Augmentation for Adversarial Attack 3
tation of images in this domain have a fixed pattern [1,54], e.g., low-frequency
components of an image correspond to its contour. Specifically, the spectrum
saliency map is defined as the gradient of model loss function w.r.t. the fre-
quency spectrum of input image. As illustrated in Figure 1 (d∼g), spectrum
saliency maps of different models significantly vary from each other, which clearly
reveals that each model has different interests in the same frequency component.
Motivated by this, we consider tuning the spectrum saliency map to simulate
more diverse substitute models, thus generating more transferable adversarial
examples. To that end, we propose a spectrum transformation based on (dis-
crete cosine transform) DCT and (inverse discrete cosine transform) IDCT tech-
niques [1] to diversify input images. We theoretically prove that this spectrum
transformation can generate diverse spectrum saliency maps and thus simulate
diverse substitute models. As demonstrated in Figure 1 (a∼c), after averaging
results of diverse augmented models, only our resulting spectrum saliency map
can cover almost all those of other models. This demonstrates our proposed
spectrum transformation can effectively narrow the gap between the substitute
model and victim model. To sum up, our main contributions are as follows:
1) We discover that augmented models derived from the spatial domain trans-
formations are not significantly diverse, which may limit the transferability of
adversarial examples.
2) To overcome this limitation, we introduce the spectrum saliency map
(based on a frequency domain perspective) to investigate the differences among
models. Inspired by our finds, we propose a novel Spectrum Simulation Attack
to effectively narrow the gap between the substitute model and victim model.
3) Extensive experiments on the ImageNet dataset highlight the effective-
ness of our proposed method. Remarkably, compared to state-of-the-art transfer-
based attacks, our method improves the attack success rate by 6.3%∼12.2% for
normally trained models and 5.6%∼23.1% for defense models.
```

## 原文图表

![page-02-image-01.png · PDF 第 2 页](assets/page-02-image-01.png)
![page-02-image-02.png · PDF 第 2 页](assets/page-02-image-02.png)
![page-02-image-03.png · PDF 第 2 页](assets/page-02-image-03.png)
![page-02-image-04.png · PDF 第 2 页](assets/page-02-image-04.png)
![page-02-image-05.png · PDF 第 2 页](assets/page-02-image-05.png)
![page-02-image-06.png · PDF 第 2 页](assets/page-02-image-06.png)
![page-02-image-07.png · PDF 第 2 页](assets/page-02-image-07.png)
![page-02-image-08.png · PDF 第 2 页](assets/page-02-image-08.png)

<!-- pdf-extraction:end -->
