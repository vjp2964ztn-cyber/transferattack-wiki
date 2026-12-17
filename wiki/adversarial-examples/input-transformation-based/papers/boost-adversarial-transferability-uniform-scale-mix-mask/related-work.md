---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Boost Adversarial Transferability by Uniform Scale and Mix Mask Method
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2311.12051v1
  title: Boost Adversarial Transferability by Uniform Scale and Mix Mask Method
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Work
Attack methods can be categorized into two types based
on the attacker’s knowledge of the victim model: white-box
attacks [19] and black-box attacks. In white-box attacks,
the attacker has access to all information about the target
model, such as its architecture and parameters, to generate
adversarial examples. In contrast, black-box attacks only
allow attackers to have query permissions.
2.1. White-box Adversarial Attack
Fast Gradient Sign Method (FGSM)[7] sets the opti-
mization objective to maximize the loss of classification
function and makes the sign of input gradient as noise
for benign image. Basic Iterative Method (BIM)[13] ex-
tends the idea of FGSM by applying multiple iterations of
small perturbations to achieve better white-box attack per-
formance. DeepFool[20] leads adversarial examples close
to decision boundary continuously in iterations. Carlini and
Wagner attacks (C&W)[2] is an optimizer-based method
which aims to minimize the distance between adversarial
example and benign image subject to classification error.
Although these methods can achieve nearly 100% suc-
cess rates in white-box attack setting, when tested on other
black-box models, the adversarial examples show weak
transferability due to overfitting with the source model.
2.2. Black-box Adversarial Attack
It is more challenging in black-box attack scenarios be-
cause attackers are absolutely ignorant of victim model but
only obtain model output. There are two sorts of black-box
attack algorithms. One is query-based attacks[1, 8, 12, 25,
27] while the other is transfer-based attacks. Query-based
attacks design query samples purposefully and optimize ad-
versarial noise based on query results. However, it is im-
practical in physical world because of the huge amount of
query operations.
Instead, based on the phenomenon that adversarial exam-
ples generated for one model might mislead another model,
transfer-based attacks works by attacking a local surrogate
model. To enhance transferability, existing transfer-based
attacks usually utilize several avenues to craft adversarial
examples.
2
Optimizer-based attacks. Dong et al.[3] use momen-
tum to help escape from poor local minima in multiple it-
erations, denoted as MI-FGSM. Lin et al.[16] substitute the
image which moves forward in the direction of momentum
for source image to calculate gradient with the main idea
of looking ahead. Wang et al.[32] estimate momentum on
several samples which crafted on previous gradient’s direc-
tion repeatedly. Wang et al.[30] utilize the average value
of gradient difference between source image and surround-
ing samples to swap adversarial examples, achieving higher
transferability.
Mid-layer-based attacks. Zhou et al.[39] introduce two
terms into loss function, where the first term is used to max-
imize the distance of feature maps between the input image
and adversarial examples while the second term aim to re-
duce high-frequency disturbances. Huang et al.[11] shift
the adversarial noise to enlarge the distance of specific layer
in DNNs between the benign image and adversarial exam-
ples. Ganeshan et al.[5] design a novel loss function which
reduces the activation of supporting current class prediction
and enhances the activation of assisting other class predic-
tion. Wu et al.[34] optimize adversarial examples by maxi-
mizing the distance of attention map between the adversar-
ial examples and the original image.
Ensemble-model attacks. Liu et al.[17] argue that the
adversarial examples might have the stronger transferabil-
ity if they can the cheat more networks. They attack mul-
tiple models simultaneously and aim to maximize the sum
of model losses. Li et al.[15] introduce dropout layers into
source model and acquire ghost networks by setting differ-
ent parameters. In each iteration, the surrogate model is
selected randomly from network collection, known as lon-
gitudinal ensemble. Xiong et al.[36] tune the ensemble gra-
dient in order to reduce the variance of ensemble gradient
for each single gradient.
Input transformation based attacks. Xie et al.[35]
propose the first attack method based on input transforma-
tion. They resize the input image randomly and expand
it to a fixed size by filling pixels. Dong et al.[3] use a
set of translated images to optimize adversarial examples.
To reduce computation complexity, they apply convolution
kernel to convolve the gradient. Lin et al.[16] assume
the scale-invariant property of DNNs and propose an at-
tack method working by calculating the gradient by several
scaled copies, denoted as SIM. Wang et al.[31] observe that
introducing the information of images in other categories
during generating examples can improve the transferability
significantly. They propose an Admix method which mixes
source image and the images with different labels. Wang et
al. [33] divide input image into several regions and apply
various transformations onto the image blocks while retain-
ing the structure of image.
3. Preliminary
In this section, we will first define the notations used for
generating adversarial examples. Then, we will discuss the
limitations of the SIM and Admix methods and state the
motivation behind our work.
3.1. Problem Settings
Adversarial attack tries to create an adversarial example
xadv from a benign image x. The victim model, typically
a deep learning model, is denoted as f , with parameters θ.
The output of the victim model is f (x, θ) ∈ RK , where K
is the number of classes. The true label of x is represented
as y, and the loss function of f is denoted as J(f (x; θ), y).
The objective of the attack method is to generate an adver-
sarial example within a specified constraint, such that the
victim model misclassifies it. This can be achieved by gen-
erating xadv , which satisfies ∥xadv − x∥p < ϵ, and results
in f (xadv ; θ) ̸= f (x; θ). The most common constraint used
in adversarial attacks is the L∞ norm.
3.2. Motivation
To enhance adversarial transferability, the Scale-
Invariant Method (SIM) [16] utilizes the gradient from mul-
tiple scaled images to generate adversarial examples. The
key concept of SIM is the scale-invariant property of Deep
Neural Networks (DNNs), which means that the network
produces similar predictions for inputs of different scales.
The core of SIM is using scaling transformation S(x) to
modify the input image, which is represented as follows:
Si(x) = x/2i, (1)
where i is the indicator of scale copies. Description for the
updating strategy of SIM is
xadv t+1 = xadv t +α∗sign( 1 m
m−1∑
i=0
∇xadv t J(f (Si(xadv t ); θ), y)),
(2)
where m is the number of scale copies, ∇(·) is the gradient,
sign(·) is the direction function, α is updating rate and t is
the iteration round indicator.
SIM is based on the assumption of the scale-invariant
property of DNNs, where the model has similar losses for
a certain degree of scale-changed images as it does for
the original image. SIM uses the scaling transformation
Si(x) = x/2i and a hyper-parameter m to limit the number
of scale copies, with a higher m representing more general
feature information. However, when m is greater than a cer-
tain degree, SIM’s performance starts to decline, as shown
in Figure 2. This is because the pixel values in Si(x) tend to
0 when i is a large integer, resulting in a nearly black image.
This can negatively affect the generalization of features and
lead to a decrease in performance. Therefore, we believe
3
       

1 XP EHURIVFDOHFRSLHVmLQ6 ,0





$YHUDJH$WWDFN6XFFHVV5DWH


Figure 2. Average attack success rates (%) of SIM when attacking
five pretrained models. The examples are crafted on Inc-v3 model.
that using the gradient of such scaled images to generate ad-
versarial noise can reduce transferability, and a lower bound
for the scale change is necessary.
Unlike SIM, the mixup strategy enhances adversarial
transferability by introducing features from other classes.
Admix [31], the current state-of-the-art mixup strategy, ad-
dresses the issue of the mixup portion of the mixed image
using linear weights η. This is represented as xmixed =
x + η · x′, where x is the input image and x′ is the mixed
image. However, there are two problems arise.
The first problem with the Admix method is that for a
random pixel Px′ in x′, even if η decreases its value, it is
still unpredictable whether the pixel value will be greater
than the corresponding pixel Px in x. This means that the
condition Px < η · Px′ will always be true, unless η is very
close to 0. However, mixed image will lose efficacy when η
is too small. As a result, the mixed image xmixed will have
a larger portion from the image of another category in some
pixel positions, which can significantly disrupt the feature
information of the original image x.
The second issue with Admix is that the pixel values in
x′ are always positive, which only increases input diversity
in the positive direction. This results in a limited range of
mixing options. It may be more effective to mix the image
in a negative direction as well.
```

<!-- pdf-extraction:end -->
