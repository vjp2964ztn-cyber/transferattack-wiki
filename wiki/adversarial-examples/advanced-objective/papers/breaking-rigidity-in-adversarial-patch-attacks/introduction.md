---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Breaking Rigidity in Adversarial Patch Attacks
section: introduction
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://eccv.ecva.net/virtual/2026/poster/5898
  title: Breaking Rigidity in Adversarial Patch Attacks
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
1 Introduction
Since Deep Neural Networks (DNNs) and Vision-Language Models (VLMs) are
utilized in a wide range of contexts, including security-related and mission-critical
applications [3,4,9,26,38,63], researchers consider understanding their proper
security of utmost significance nowadays. Nonetheless, DNNs and VLMs are
vulnerable to adversarial perturbation of input data [34,43,54,61], posing a
significant security risk to DNN-based classifiers and the current trend of VLMs
for image classification tasks in the real world. To mitigate potential risks and
further investigate the robustness of DNNs and VLMs, researchers highly benefit
at the current research stage by identifying and revealing as many of their “blind
spots” as possible and ensure that researchers develop universal security.
On that line, numerous techniques develop adversarial patch examples [2,5,
8,36] to identify the vulnerability of DNNs. Interestingly, most of the existing
patch-based attacks employ fixed shapes like circles or squares, limiting the
concept of universality in defense. To the best of our knowledge, only a few
deformable shape-based adversarial patch methods have recently been proposed,
such as [7]. However, these approach generate adversarial patches locally for
each image, optimizing shape and texture in a per-image manner rather than
learning a single universal patch across a dataset. Moreover, their deformation
strategy relies on a central point with radial rays, which often produces sharp
and irregular boundaries, resulting in unnatural shapes that are difficult to
deploy in real-world scenarios. In contrast, our method focuses on generating a
smooth deformable shape universal adversarial patch for a chosen target class,
sequentially optimizing geometry and texture to improve generalization, and
practical applicability. The patch is called universal because the same optimized
patch is applied to many different images. Not just from the visual perspective,
Fig. 1 highlights the necessity of having smooth deformable patches over fixed-
shape patches for trustworthy security against adversarial patch attacks. Fig. 1(a)
Breaking Rigidity in Adversarial Patch Attacks 3
shows that LLaVA-NeXT [27] successfully detects fixed square patches, explicitly
stating that the image appears adversarial. In contrast, Fig. 1(b) demonstrates
that the same model fails to recognize our smooth deformable patches. One
might argue that VLM is not trained for patch detection, but it is true for fixed
shapes as well; however, VLM is still effective in its detection, but fails against the
proposed patches. Moreover, it is worth noting that we have not utilized any VLM
knowledge in patch generation. Fig. 1(c) shows that a recent adversarial patch
detector, NAPGuard [55], achieves 64.07% mAP on square patches but drops
to 45.97% mAP when evaluated on proposed deformable patches, highlighting
poor generalization. Finally Fig. 1(d) represents the mean detection accuracy of
AdvPatchXAI [24] in unseen patch setting on square and our proposed deformable
patches, reinforcing the vulnerability of existing defense methods.
In response to advancing the research in defending adversarial patches, we
have proposed an universal adversarial patch generation algorithm overcoming the
following primary challenges: (1) existing deformable patches are often irregular,
insufficiently flexible, or optimized separately for each image, which limits their
generalization in universal attack settings [8,15]; (2) Adversarial patches should
have a high attack performance. They must be transferable across different DNNs
and VLMs because attackers typically do not have detailed knowledge of the
target model in the real world. To address these issues, we design a novel shape
search method using a centripetal Catmull-Rom spline to achieve compact and
smooth shapes discussed in section 3. The proposed deformable patches have
extensively demonstrated their attack success against several state-of-the-art
image classification models. The vulnerabilities of image classification models
highlight the need for varied, deformable patches to reveal true network sensitivity.
Our proposed patches also serve as stronger training data for patch detectors,
emphasizing that robust security depends on both model design and data quality.
Although defense development is not our primary focus, it remains an important
direction for future work. In summary, the contributions of this research paper
are:
– We propose a novel universal optimization framework to generate smooth,
deformable adversarial patches with high attack success and low robust
accuracy.
– We introduce two adversarial patch datasets (20 patches, 10 classes, 2 shape
types) as benchmarks for evaluating vulnerabilities of SOTA vision models.
– Extensive experiments demonstrate strong transferability and superiority
over existing adversarial patch methods.
– A preliminary study shows that training with our deformable patches improves
robustness against diverse patch attacks, and we further assess the capability
of VLMs in detecting adversarial patches [37,61].
```

<!-- pdf-extraction:end -->
