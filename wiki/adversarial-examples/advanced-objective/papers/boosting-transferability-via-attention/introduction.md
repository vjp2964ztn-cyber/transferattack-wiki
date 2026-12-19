---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-19T13:19:35+00:00'
paper_title: Boosting the Transferability of Adversarial Samples via Attention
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
1. Introduction
Deep neural networks (DNNs) have emerged as a
cutting-edge solution to a broad spectrum of real-world ap-
plications, such as object detection, speech recognition, and
machine translation [27]. Despite the impressive perfor-
mance of these deep learning techniques, they are surpris-
ingly vulnerable to the so-called adversarial samples [36].
For example, by imposing human-imperceptible noises on
legitimate images purposefully, the resultant adversarial in-
put can incur erroneous predictions from state-of-the-art im-
age classiﬁers. It raises growing concerns over the reliabil-
ity of these high-performance black boxes and hinders the
deployment of these models in practice, especially in safety-
and security-sensitive domains such as autonomous driving
and medical diagnosis [3].
∗Corresponding author.
Attacks thus play an important part in evaluating a model
and revealing its blind spots before deployment, and one of
the most fundamental and recognized tasks is to generate
adversarial images against DNN image classiﬁers [3]. To
simulate the threat a DNN image classiﬁer may face, there
are generally two kinds of threat models considered in the
literature [20]. One is white-box settings, where attackers
have full access to the victim model, such as the model
architectures and parameters. The other one is black-box
settings, where attackers only possess query access to the
target model, namely, offering input images and obtaining
output predictions.
Corresponding to the threat models that they are tailored
for, there exist two sorts of attacks: white-box attacks and
black-box ones [20]. White-box attacks can exploit the ex-
act gradient information of the victim model to craft mali-
cious instances [36, 9, 5], while black-box attacks can be
further divided into two categories according to the mecha-
nism attackers adopt [8]. One is query-based, and the other
one is transfer-based. Query-based black-box attacks usu-
ally require excessive queries before a successful trial [16].
On the contrary, without the feedback information from the
target model, transfer-based black-box attacks devise adver-
sarial samples with off-the-shelf local models (i.e., source
models) and directly harness the resultant example to fool
the remote target model (i.e., victim models) [41, 8].
Among these two sorts of black-box attacks, the
transfer-based one has attracted ever-increasing attention
recently [8]. In general, only costly query access to de-
ployed models is available in practice. Therefore, white-
box attacks hardly reﬂect the possible threat to a model,
while query-based attacks have less practical applicability
than the transfer-based counterparts due to the prohibitive
query cost they may incur [8].
Thanks to the observed cross-model transferability of ad-
versarial samples, a popular practice is to freely employ
any white-box attack strategy as transfer-based black-box
attacks [21]. Unfortunately, the malicious images synthe-
sized by such a scheme are prone to overﬁt to the exclu-
sive blind spots of the source model [39, 8, 41, 7]. Specif-
ically, although the crafted adversarial samples can attack
1161
Inception V3
VGG 16
 ResNet V2
Figure 1: The attention heatmaps of three representative
models (VGG 16 [33], ResNet V2 [12, 13], and Inception
V3 [35]) for a cat prediction. The visualization is generated
with the technique of [30] as detailed in Section 4.2. Redder
regions possess higher importance to the model decision.
the source model with near 100% success rates, they suffer
from limited success against the target model.
In this work, we aim to promote such transfer-based at-
tacks, which requires improving the transferability of ad-
versarial samples crafted with white-box attack strategies.
We expect that the crux is to guide the search of adversarial
images towards the common vulnerable directions of both
the source and the target models. Therefore, it inspires us to
seek for the common characteristics of diverse models and
exploit such information to ameliorate the overﬁtting issue.
We discover that before different models arrive at a cor-
rect decision, they should ﬁrst extract various features and
then weigh these features appropriately, namely, allocating
suitable attention over extracted features1. Although some
models may adopt exclusive feature extractors, the most
critical features that diverse architectures employ tend to
overlap largely in our numerous observations. For instance,
as demonstrated in Figure 1, when different models recog-
nize a cat image, albeit one of the models (Inception V3)
also looks for features extracted from the cat neck, all of
them tend to pay attention to the face-related features spon-
taneously.
The similarity among different models in the employed
features inspires us to exploit the model’s attention to
guide the search of adversarial perturbations. Figure 2 il-
lustrates the proposed strategy. In short, we ﬁrst adopt
back-propagated gradients to approximate the importance
of different features to model decisions (i.e., attention ex-
traction). Then we require the adversarial manipulation to
contaminate attention-weighed feature outputs. As a result,
the synthesized malicious noise can focus on undermining
the most vital image features that the local source model
employs (i.e., critical feature destruction). Since differ-
ent models strongly rely on such features, we can alleviate
overﬁtting to a speciﬁc source model and boost the transfer-
ability of resultant adversarial samples.
In summary, we would like to highlight the following
1In this work, we consistently employ the term “feature” to refer to
the hidden representations of images extracted by middle layers of DNNs,
rather than the raw image pixels.
Face
𝛼1
𝛼𝑛
𝛼2
𝛼1 ∗ + 𝛼2 ∗ + + 𝛼𝑛 ∗
Cat
Cat
Gradient
Backpropagation
Attention
Extraction
() 𝛼2 > 𝛼𝑛 > ⋯





Critical Feature
Destruction
()
Figure 2: The proposed procedure of model attention ex-
traction and its application to guide the search of decep-
tive samples towards critical feature destruction. See Sec-
tion 4 for details.
contributions of this work:
• We propose a novel strategy to boost the transferabil-
ity of adversarial images. It features an introduction
of model attention to regularize the search of decep-
tive noises, which mitigates overﬁtting to speciﬁc blind
spots of the source model.
• Extensive experiments show that our attention-guided
transfer attack (ATA) can severely compromise di-
verse top-performance image classiﬁers and defended
ones. Empirical results also witness the superior per-
formance of our proposal to state-of-the-art bench-
marks in both white-box and black-box scenarios.
• We show that our strategy is generally compatible with
other transfer-based attacks and can be conveniently
integrated into several state-of-the-art approaches to
improve their performance.
```

## 原文图表

![fig1-attention-heatmaps.png · PDF 第 2 页](assets/fig1-attention-heatmaps.png)
![fig2-ata-procedure.png · PDF 第 2 页](assets/fig2-ata-procedure.png)

<!-- pdf-extraction:end -->
