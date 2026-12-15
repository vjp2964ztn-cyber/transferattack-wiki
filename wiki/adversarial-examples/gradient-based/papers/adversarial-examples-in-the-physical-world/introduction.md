---
type: Gradient-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: deepseek-v4.1-flash/agent
  at: '2026-12-07T13:28:56+00:00'
paper_title: Adversarial Examples in the Physical World
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
related:
- abstract.md
- method.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
perceived through the camera.
1 I NTRODUCTION
(a) Image from dataset
 (b) Clean image
 (c) Adv. image,ϵ = 4
 (d) Adv. image,ϵ = 8
Figure 1: Demonstration of a black box attack (in which the attack is constructed without access to
the model) on a phone app for image classiﬁcation using physical adversarial examples. We took
a clean image from the dataset (a) and used it to generate adversarial images with various sizes of
adversarial perturbationϵ. Then we printed clean and adversarial images and used the TensorFlow
Camera Demo app to classify them. A clean image (b) is recognized correctly as a “washer” when
perceived through the camera, while adversarial images (c) and (d) are misclassiﬁed. See video of
full demo at https://youtu.be/zQ_uMenoBCk.
1
arXiv:1607.02533v4  [cs.CV]  11 Feb 2017
Workshop track - ICLR 2017
Recent advances in machine learning and deep neural networks enabled researchers to solve multiple
important practical problems like image, video, text classiﬁcation and others (Krizhevsky et al.,
2012; Hinton et al., 2012; Bahdanau et al., 2015).
However, machine learning models are often vulnerable to adversarial manipulation of their input in-
tended to cause incorrect classiﬁcation (Dalvi et al., 2004). In particular, neural networks and many
other categories of machine learning models are highly vulnerable to attacks based on small modiﬁ-
cations of the input to the model at test time (Biggio et al., 2013; Szegedy et al., 2014; Goodfellow
et al., 2014; Papernot et al., 2016b).
The problem can be summarized as follows. Let’s say there is a machine learning system M and
input sampleC which we call a clean example. Let’s assume that sampleC is correctly classiﬁed by
the machine learning system, i.e. M (C) = ytrue. It’s possible to construct an adversarial example
A which is perceptually indistinguishable from C but is classiﬁed incorrectly, i.e. M (A)̸= ytrue.
These adversarial examples are misclassiﬁed far more often than examples that have been perturbed
by noise, even if the magnitude of the noise is much larger than the magnitude of the adversarial
perturbation (Szegedy et al., 2014).
Adversarial examples pose potential security threats for practical machine learning applications.
In particular, Szegedy et al. (2014) showed that an adversarial example that was designed to be
misclassiﬁed by a model M1 is often also misclassiﬁed by a model M2. This adversarial example
transferability property means that it is possible to generate adversarial examples and perform a mis-
classiﬁcation attack on a machine learning system without access to the underlying model. Papernot
et al. (2016a) and Papernot et al. (2016b) demonstrated such attacks in realistic scenarios.
However all prior work on adversarial examples for neural networks made use of a threat model
in which the attacker can supply input directly to the machine learning model. Prior to this work,
it was not known whether adversarial examples would remain misclassiﬁed if the examples were
constructed in the physical world and observed through a camera.
Such a threat model can describe some scenarios in which attacks can take place entirely within a
computer, such as as evading spam ﬁlters or malware detectors (Biggio et al., 2013; Nelson et al.).
However, many practical machine learning systems operate in the physical world. Possible exam-
ples include but are not limited to: robots perceiving world through cameras and other sensors, video
surveillance systems, and mobile applications for image or sound classiﬁcation. In such scenarios
the adversary cannot rely on the ability of ﬁne-grained per-pixel modiﬁcations of the input data. The
following question thus arises: is it still possible to craft adversarial examples and perform adver-
sarial attacks on machine learning systems which are operating in the physical world and perceiving
data through various sensors, rather than digital representation?
Some prior work has addressed the problem of physical attacks against machine learning systems,
but not in the context of fooling neural networks by making very small perturbations of the input.
For example, Carlini et al. (2016) demonstrate an attack that can create audio inputs that mobile
phones recognize as containing intelligible voice commands, but that humans hear as an unintelli-
gible voice. Face recognition systems based on photos are vulnerable to replay attacks, in which a
previously captured image of an authorized user’s face is presented to the camera instead of an actual
face (Smith et al., 2015). Adversarial examples could in principle be applied in either of these phys-
ical domains. An adversarial example for the voice command domain would consist of a recording
that seems to be innocuous to a human observer (such as a song) but contains voice commands rec-
ognized by a machine learning algorithm. An adversarial example for the face recognition domain
might consist of very subtle markings applied to a person’s face, so that a human observer would
recognize their identity correctly, but a machine learning system would recognize them as being a
different person. The most similar work to this paper is Sharif et al. (2016), which appeared publicly
after our work but had been submitted to a conference earlier. Sharif et al. (2016) also print images
of adversarial examples on paper and demonstrated that the printed images fool image recognition
systems when photographed. The main differences between their work and ours are that: (1) we
use a cheap closed-form attack for most of our experiments, while Sharif et al. (2016) use a more
expensive attack based on an optimization algorithm, (2) we make no particular effort to modify our
adversarial examples to improve their chances of surviving the printing and photography process.
We simply make the scientiﬁc observation that very many adversarial examples do survive this pro-
cess without any intervention. Sharif et al. (2016) introduce extra features to make their attacks work
2
Workshop track - ICLR 2017
as best as possible for practical attacks against face recognition systems. (3) Sharif et al. (2016) are
restricted in the number of pixels they can modify (only those on the glasses frames) but can modify
those pixels by a large amount; we are restricted in the amount we can modify a pixel but are free to
modify all of them.
To investigate the extent to which adversarial examples survive in the physical world, we conducted
an experiment with a pre-trained ImageNet Inception classiﬁer (Szegedy et al., 2015). We generated
adversarial examples for this model, then we fed these examples to the classiﬁer through a cell-
phone camera and measured the classiﬁcation accuracy. This scenario is a simple physical world
system which perceives data through a camera and then runs image classiﬁcation. We found that
a large fraction of adversarial examples generated for the original model remain misclassiﬁed even
when perceived through a camera.1
Surprisingly, our attack methodology required no modiﬁcation to account for the presence of the
camera—the simplest possible attack of using adversarial examples crafted for the Inception model
resulted in adversarial examples that successfully transferred to the union of the camera and Incep-
tion. Our results thus provide a lower bound on the attack success rate that could be achieved with
more specialized attacks that explicitly model the camera while crafting the adversarial example.
One limitation of our results is that we have assumed a threat model under which the attacker has
full knowledge of the model architecture and parameter values. This is primarily so that we can
use a single Inception v3 model in all experiments, without having to devise and train a different
high-performing model. The adversarial example transfer property implies that our results could be
extended trivially to the scenario where the attacker does not have access to the model description
(Szegedy et al., 2014; Goodfellow et al., 2014; Papernot et al., 2016b). While we haven’t run detailed
experiments to study transferability of physical adversarial examples we were able to build a simple
phone application to demonstrate potential adversarial black box attack in the physical world, see
ﬁg. 1.
To better understand how the non-trivial image transformations caused by the camera affect adver-
sarial example transferability, we conducted a series of additional experiments where we studied
how adversarial examples transfer across several speciﬁc kinds of synthetic image transformations.
The rest of the paper is structured as follows: In Section 2, we review different methods which we
used to generate adversarial examples. This is followed in Section 3 by details about our “physical
world” experimental set-up and results. Finally, Section 4 describes our experiments with various
artiﬁcial image transformations (like changing brightness, contrast, etc...) and how they affect ad-
```

<!-- pdf-extraction:end -->
