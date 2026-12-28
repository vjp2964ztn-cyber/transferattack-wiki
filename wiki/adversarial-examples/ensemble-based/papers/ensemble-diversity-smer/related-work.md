---
type: Ensemble-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Ensemble Diversity Facilitates Adversarial Transferability
section: related-work
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/CVPR2024/html/Tang_Ensemble_Diversity_Facilitates_Adversarial_Transferability_CVPR_2024_paper.html
  title: Ensemble Diversity Facilitates Adversarial Transferability
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Work
Gradient-based Attacks. Gradient descent, the primary
optimization method for CNNs, can have an inverse effect
when employing gradient ascent. Consequently, numerous
methods have emerged to integrate single surrogates for
transfer-based black-box attacks. Goodfellow et al. [11]
introduced the fast gradient sign method (FGSM) for ad-
versarial attacks in one step. Iterative strategies [20, 25]
extend the Attack Success Rate (ASR) of one-step attacks.
Attacks with momentum [8] enhance transferability and ef-
fectiveness in black-box scenarios. Techniques like ran-
dom resizing, padding [44], translation-invariant methods
[9], and scale-invariant methods [21] reshape inputs to im-
prove transferable attack performance.
The performance of transfer-based black-box attacks
with a single surrogate falls below expectations due to lim-
ited transferability.
Ensemble-based Attacks. The ensemble-based method
has shown promise in enhancing the performance of
transfer-based attacks [22]. Three common approaches to
ensemble include ensemble on predictions, ensemble on
loss, and ensemble on logits, with the latter proving more
effective [8]. Consequently, recent studies predominantly
focus on leveraging ensemble surrogates for improved efﬁ-
cacy and efﬁciency. Zheng et al. [47] explore generating
adversarial examples using meta-learning with separate en-
semble surrogates. Addressing potential issues with vanish-
ing gradients during attacks, SVRE [45] reduces gradient
variance using SVRG [18]. To mitigate discrepancies be-
tween CNNs and ViTs [3], AdaEA [6] fuses ensemble out-
puts by monitoring discrepancy ratios and updates direction
using a disparity-reduced ﬁlter, thereby reducing perturba-
tion discrepancies among surrogates.
Despite the signiﬁcant results presented by the afore-
mentioned pioneering ensemble-based approaches, their at-
tack performance requires further improvement, whether
the victim is homogeneous or heterogeneous.
Defensive Methods. Due to the susceptibility of Deep Neu-
ral Networks (DNNs) to adversarial attacks, several studies
have emphasized the need for robustness enhancement. Ad-
versarial training has proven effective in bolstering classi-
ﬁer robustness [25, 27, 36]. Additionally, other approaches
directly operate on input adversarial examples, such as re-
versing adversarial features [29, 46], utilizing compression
techniques [12, 23], and employing randomized smoothing
[17]. Furthermore, the emergence of recent ViT [3] has
demonstrated superior performance compared to conven-
tional CNNs, albeit with a similar vulnerability to adversar-
ial attacks. Consequently, defensive approaches have been
proposed, focusing on structural modiﬁcations for state-of-
the-art recognition models. For instance, the Robust Vision
Transformer [28] enhances ViT blocks with robust transfor-
mations, while Mao etal. [26] improve the generalization
and robustness of ViT through discrete representation, re-
sulting in Robust ViTs equipped with innovative architec-
tures and resilience against adversaries.
In general, the versatility of adversarial attacks against
both CNNs and ViTs can be more effectively gauged
through advanced defensive methods, especially consider-
ing that commonly trained models have been extensively
scrutinized and exhibit superior ASR [45].
Algorithm 1 SMER with MI-FGSM attack algorithm
Input: A benign image x and its corresponding label y, en-
semble surrogates {f1,f2,...,fM}, cross-entropy loss J,
ensemble weights {ω1,ω2,...,ωM}, reinforcement learn-
ing reward R, weights update scheme Sh, perturbation
norm L∞ and bound ε, number of iterations T , number of
internal loops K, step size α, internal step size β, decay
factor µ, internal decay factor ˜µ.
Output: Adversarial example ˆx with ‖ˆx−x‖∞≤ε.
1: α = ε/T ;
2: g0 = 0; ˆx0 = x;
3: Initialize ensemble surrogates ωf (x);
4: Initialize Sh;
5: for t = 0 to T − 1 do
6: ˜g0 = 0; ˜x0 = ˆxt;
7: Initialize model action ξ;
8: for k = 0 to K− 1 do
9: Calculate logits l(˜xk) = ωξk ·fξk (˜xk);
10: Update internal gradient
˜gk+1 = ˜µ· ˜gk + ∇J(l(˜xk ),y) ‖∇J(l(˜xk ),y)‖1 ;
11: Calculate reward R = J(∑M i=1 ωifi(˜xk),y);
12: Update w by Sh(R);
13: ˜xk+1 = Clipε x(˜xk + β·sign(˜gk+1));
14: end for
15: Update gradient gt+1 = µ·gt + ˜gK ‖˜gK ‖1 ;
16: ˆxt+1 = Clipε x(ˆxt + α·sign(gt+1));
17: end for
18: return ˆx = ˆxT .
```

<!-- pdf-extraction:end -->
