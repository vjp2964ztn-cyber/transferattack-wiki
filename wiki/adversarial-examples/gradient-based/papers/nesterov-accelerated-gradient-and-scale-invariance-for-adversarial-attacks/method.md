---
type: Gradient-based
title: Method
description: 比较式（3）与式（6）–（8）的梯度求值位置，查阅式（9）的尺度副本目标和模型增强定义。
status: draft
coverage: partial
tags:
- paper
generated:
  by: process:codex
  at: '2026-12-02T14:46:11+00:00'
paper_title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
section: method
resource: paper.pdf#page=4
sources:
- id: pdf
  resource: paper.pdf#page=4
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1908.06281v5
  title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
related:
- related-work.md
- experiment.md
- appendix.md
- /adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/method.md
- /adversarial-examples/thoughts/problems/P-0003-ni-fgsm-paper-parameters.md
---

# Method

[查看原始 PDF](paper.pdf#page=4)

<!-- pdf-extraction:start -->

## 原文

```text
3 METHODOLOGY
3.1 MOTIVATION
Similar with the process of training neural networks, the process of generating adversarial examples
can also be viewed as an optimization problem. In the optimizing phase, the white-box model being
attacked to optimize the adversarial examples can be viewed as the training data on the training
process. And the adversarial examples can be viewed as the training parameters of the model. Then
in the testing phase, the black-box models to evaluate the adversarial examples can be viewed as the
testing data of the model.
From the perspective of the optimization, the transferability of the adversarial examples is similar
with the generalization ability of the trained models (Dong et al., 2018). Thus, we can migrate the
methods used to improve the generalization of models to the generation of adversarial examples, so
as to improving the transferability of adversarial examples.
Many methods have been proposed to improve the generalization ability of the deep learning mod-
els, which can be split to two aspects: (1) better optimization algorithm, such as Adam opti-
mizer(Kingma & Ba, 2014); (2) data augmentation (Simonyan & Zisserman, 2014). Correspond-
ingly, the methods to improve the transferability of adversarial examples can also be split to two
aspects: (1) better optimization algorithm, such as MI-FGSM, which applies the idea of momen-
tum; (2) model augmentation (i.e., ensemble attack on multiple models), such as the work of Dong
et al. (2018), which considers to attack multiple models simultaneously. Based on above analysis,
we aim to improve the transferability of adversarial examples by applying the idea of Nesterov ac-
celerated gradient for optimization and using a set of scaled images to achieve model augmentation.
3.2 NESTEROV ITERATIVE FAST GRADIENT SIGN METHOD
Nesterov Accelerated Gradient (NAG) (Nesterov, 1983) is a slight variation of normal gradient
descent, which can speed up the training process and improve the convergence signiﬁcantly. NAG
can be viewed as an improved momentum method, which can be expressed as:
vt+1 = µ·vt + ∇θt J(θt −α·µ·vt),
θt+1 = θt −α·vt+1. (5)
Typical gradient-based iterative attacks (e.g., I-FGSM) greedily perturb the images in the direction
of the sign of the gradient at each iteration, which usually falls into poor local maxima, and shows
weak transferability than single-step attacks (e.g., FGSM). Dong et al. (2018) show that adopting
momentum (Polyak, 1964) into attacks can stabilize the update directions, which helps to escape
from poor local maxima and improve the transferability. Compared to momentum, beyond stabilize
the update directions, the anticipatory update of NAG gives previous accumulated gradient a correc-
tion that helps to effectively look ahead. Such looking ahead property of NAG can help us escape
from poor local maxima easier and faster, resulting in the improvement on transferability.
We integrate NAG into the iterative gradient-based attack to leverage the looking ahead property
of NAG and build a robust adversarial attack, which we refer to as NI-FGSM (Nesterov Iterative
Fast Gradient Sign Method). Speciﬁcally, we make a jump in the direction of previous accumulated
gradients before computing the gradients in each iteration. Start with g0 = 0, the update procedure
of NI-FGSM can be formalized as follows:
xnes t = xadv t + α·µ·gt, (6)
gt+1 = µ·gt + ∇xJ(xnes t ,ytrue) ‖∇xJ(xnes t ,ytrue)‖1 , (7)
xadv t+1 = Clipϵ x{xadv t + α· sign(gt+1)}, (8)
where gt denotes the accumulated gradients at the iteration t, and µ denotes the decay factor of gt.
3.3 SCALE-INVARIANT ATTACK METHOD
Besides considering a better optimization algorithm for the adversaries, we can also improve the
transferability of adversarial examples by model augmentation. We ﬁrst introduce a formal deﬁnition
of loss-preserving transformation and model augmentation as follows.
4
Published as a conference paper at ICLR 2020
Deﬁnition 1 Loss-preserving Transformation. Given an input x with its ground-truth label ytrue
and a classiﬁer f (x) : x∈X→y ∈Y with the cross-entropy loss J(x,y), if there exists an input
transformation T (·) that satisﬁes J(T (x),ytrue) ≈ J(x,ytrue) for any x ∈X , we say T (·) is a
loss-preserving transformation.
Deﬁnition 2 Model Augmentation. Given an input x with its ground-truth label ytrue and a model
f (x) : x ∈ X → y ∈ Y with the cross-entropy loss J(x,y), if there exists a loss-preserving
transformation T (·), then we derive a new model by f′(x) = f (T (x)) from the original model f.
we deﬁne such derivation of models as model augmentation.
Intuitively, similar to the generalization of models that can be improved by feeding more training
data, the transferability of adversarial examples can be improved by attacking more models simulta-
neously. Dong et al. (2018) enhance the gradient-based attack by attacking an ensemble of models.
However, their approach requires training a set of different models to attack, which has a large com-
putational cost. Instead, in this work, we derive an ensemble of models from the original model by
model augmentation, which is a simple way of obtaining multiple models via the loss-preserving
transformation.
To get the loss-preserving transformation, we discover that deep neural networks might have the
scale-invariant property, besides the translation invariance. Speciﬁcally, the loss values are similar
for the original and the scaled images on the same model, which is empirically validated in Section
4.2. Thus, the scale transformation can be served as a model augmentation method. Driven by the
above analysis, we propose a Scale-Invariant attack Method (SIM), which optimizes the adversarial
perturbations over the scale copies of the input image:
arg max
xadv
1
m
m∑
i=0
J(Si(xadv),ytrue),
s.t.
‖‖xadv −x ‖‖ ∞≤ϵ,
(9)
where Si(x) = x/2i denotes the scale copy of the input image x with the scale factor 1/2i, and
m denotes the number of the scale copies. With SIM, instead of training a set of models to attack,
we can effectively achieve ensemble attacks on multiple models by model augmentation. More
importantly, it can help avoid “overﬁtting” on the white-box model being attacked and generate
more transferable adversarial examples.
3.4 ATTACK ALGORITHM
For the gradient processing of crafting adversarial examples, NI-FGSM introduces a better optimiza-
tion algorithm to stabilize and correct the update directions at each iteration. For the ensemble attack
of crafting adversarial examples, SIM introduces model augmentation to derive multiple models to
attack from a single model. Thus, NI-FGSM and SIM can be naturally combined to build a stronger
attack, which we refer to as SI-NI-FGSM (Scale-Invariant Nesterov Iterative Fast Gradient Sign
Method). The algorithm of SI-NI-FGSM attack is summarized in Algorithm 1.
In addition, SI-NI-FGSM can be integrated with DIM (Diverse Input Method), TIM (Translation-
Invariant Method) and TI-DIM (Translation-Invariant with Diverse Input Method) as SI-NI-DIM, SI-
NI-TIM and SI-NI-TI-DIM, respectively, to further boost the transferability of adversarial examples.
The detailed algorithms for these attack methods are provided in Appendix A.
```

<!-- pdf-extraction:end -->
