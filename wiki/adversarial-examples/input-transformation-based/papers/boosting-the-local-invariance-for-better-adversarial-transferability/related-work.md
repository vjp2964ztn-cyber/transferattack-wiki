---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-03T12:30:15+00:00'
paper_title: Boosting the Local Invariance for Better Adversarial Transferability
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2503.06140
  title: Boosting the Local Invariance for Better Adversarial Transferability
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
II. RELATED WORK
In this section, we provide a brief overview of existing
adversarial attack and defense approaches.
A. Adversarial Attacks
After identifying the vulnerability of DNNs against ad-
versarial examples [11], numerous adversarial attacks have
emerged [15], [17], [19]. White-box attacks [12], [16], [40],
which have full access to the target model (e.g., gradients,
architectures, and logits), are widely used to assess the ro-
bustness of DNNs. In contrast, black-box attacks, which have
limited access to the target model, pose more severe threats
to real-world DNN-deployed applications. Black-box attacks
can be further categorized into score-based attacks [41]–
[43], decision-based attacks [44]–[46] and transfer-based at-
tacks [23], [26]. Among these, transfer-based attacks, where
the adversarial examples generated on surrogate models are
used to attack the target model without any direct access, have
garnered significant research interest [29], [36], [47]–[56].
Gradient-based attacks are popular white-box attacks
(e.g., FGSM [12], I-FGSM [16]) that exhibit superior white-
box attack performance but poor transferability. To boost ad-
versarial transferability, various approaches integrate momen-
tum to stabilize the optimization [25], [57], [58]. For instance,
MI-FGSM [24] first integrates the momentum into I-FGSM
and achieves much higher transferability. VMI-FGSM [26]
further refines gradient variance to stabilize the update direc-
tion. PGN [59] introduces a penalized gradient norm to the
original loss function, producing adversarial examples in flatter
local regions with improved transferability across models.
MUMODIG [60] improves transferability through generating
integration paths using diverse baseline samples and enforcing
the monotonicity of each path.
Numerous input transformation-based attacks have been
proposed to boost adversarial transferability [30], [31], [61].
DIM [29] improves transferability by randomly resizing and
padding the input image before the gradient calculation. Ad-
mix [30] enhances diversity by combining the original image
with a second image from a distinct category to generate
more diverse perturbations. SIA [62] applies various trans-
formations to the blocks of the input image while maintaining
its structural integrity. BSR [31] splits the image into blocks,
then shuffles and randomly rotates them. SID [63] leverages
spatial invariance by fusing global image into localized blocks
through linear or frequency domains, followed by multi-scale
downsampling and random positioning.
Additionally, model-related attacks modify the architec-
ture of the surrogate model for enhanced transferability. For
example, Linbp [33] modifies the backward propagation pro-
cess by setting the gradient of the ReLU activation function to
a constant value and scaling the gradients of residual blocks.
SGM [27] prioritizes the gradients from skip connections
over those from residual modules to improve transferabil-
ity. BPA [34] introduces a non-monotonic function as the
derivative of ReLU and integrates a temperature-controlled
softmax function to activate the truncated gradient for better
transferability. VDC [54] imports virtual dense connections
for dense gradient back-propagation in attention maps and
MLP blocks based on the forward propagation for vision
transformers. FPR [64] refines the forward propagation by
diversifying the attention map and accumulating the output
token embedding using momentum.
Advanced objective functions often perturb mid-layer fea-
tures to improve transferability [49], [52], [65]. For instance,
ILA [35] enhances the similarity of feature differences be-
tween an adversarial example and its benign counterpart on
a pre-specified layer of the source model. FIA [28] disrupts
object-aware features that significantly influence model deci-
sions to calculate the aggregated gradients for updating the
perturbation. ILPD [36] amplifies the magnitude of perturba-
tions in the adversarial direction within intermediate layers by
incorporating perturbation decay in a single-stage optimization
framework. BFA [66] partitions image features into white-
box and black-box components, generates a fitted image by
perturbing the white-box features, and then computes the fitted
gradient across images with varying degrees.
Ensemble attacks simultaneously generate adversarial ex-
amples on multiple surrogate models to enhance adversarial
transferability. Dong et al. [24] aggregate the logits from all
surrogate models to generate adversarial examples. SVRE [38]
adopts stochastic variance to reduce gradient variance between
various models. CWA [67] identifies shared vulnerabilities
across an ensemble of models to improve adversarial trans-
ferability. SMER [68] stochastically selects a single surrogate
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 3
model in each internal loop for mini-batch perturbation and
employs a reinforcement learning framework to dynamically
optimize ensemble weights.
Besides, with the development of vision-language models
(VLMs), adversarial attacks on VLMs have also gained great
research attention. AttackVLM [69] evaluates the robustness of
open-source VLMs through transfer-based attacks and query-
based strategies. Dong et al. [70] combine SSA [71] and
CWA [67] to improve transferability on commercial VLMs,
e.g. Google’s Bard. M-Attack [72] utilizes random cropping
and resizing to enhance targeted adversarial transferability
against closed-source VLMs. FOA-Attack [73] incorporates
local feature alignment and dynamically adjusts each model’s
weight, thereby yielding a substantial boost in adversarial
transferability on VLMs. MPC-Attack [74] employs multiple
vision encoders with different paradigms, concatenates their
feature representations, and jointly optimizes the perturbation
across the combined feature space.
B. Adversarial Defense
Numerous defenses have been proposed to mitigate the
threat of adversarial examples. Adversarial training [12], [19],
[20], [75] incorporates adversarial examples into the training
process, which has proven to be one of the most effective
methods for improving the model’s robustness. Fast-AT [76]
adopts a single iteration to generate adversarial examples for
training, which can significantly boost adversarial robustness.
Guo et al. [77] employed various image transformations (e.g.,
JPEG compression, etc.) to preprocess inputs before feeding
them into the models. Liao et al. [78] propose the high-
level representation guided denoiser (HGD) by minimizing
the difference between the model’s outputs on clean and
denoised images. Naseer et al. [22] developed a Neural
Representation Purifier (NRP) trained using a self-supervised
adversarial training method to purify input images. Several
certified defense methods offer verifiable defense capabilities,
such as randomized smoothing (RS) [21]. Diffusion models
for purification (DiffPure) [79] exhibit excellent potential for
adversarial defense. Besides, Xu et al. [80] proposes a self-
supervised AT method specific to ViTs, named MIMIR, uti-
lizing masked image modeling and mutual information, which
ranks top-1 on the standardised evaluation RobustBench [81].
```

<!-- pdf-extraction:end -->
