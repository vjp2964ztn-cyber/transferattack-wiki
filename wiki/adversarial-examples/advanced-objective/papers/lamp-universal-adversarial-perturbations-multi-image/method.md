---
type: Advanced objective
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained
  Models'
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2601.21220
  title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models'
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
Problem Setting
Threat Model
Adversary Objective. Given a pretrained MLLM M, our
goal is to learn imperceptible UAPs that can transfer across
different downstream MLLMs and tasks. In this setting,
the target MLLMs, datasets, and downstream tasks remain
unknown during training, and the attacker cannot control
learned text embeddings. For instance, a malicious actor
could serve image-based advertisements containing adver-
sarial noise or post adversarially perturbed images in on-
line comments. When a model processes a webpage con-
taining multiple images, the attack could still be effective
even if the adversary does not control all images or asso-
ciated text. To handle this black-box scenario, we learn ad-
versarial perturbations using a surrogate dataset and model
M. The surrogate multimodal dataset is denoted as Ds =
{(x(i), t(i))}n i=1, where Ds consists of n multimodal sam-
ples. Here, x(i) = {x(i) j }m(i) j=1 represents the set of m(i) im-
ages for the i-th sample, and t(i) is the corresponding text
prompt. The objective is to learn imperceptible universal ad-
versarial perturbations δ1, . . . , δk where ∥δk∥∞ ≤ ϵ; ϵ is the
perturbation budget and l∞ denotes the perturbation con-
straint. Here, we attack subset of images in sample m(i),
where k < m(i). We consider a multi-image setting where
a user is expected to provide multiple images when query-
ing a target MLLM. An attacker can use the learned UAPs
to corrupt a subset of the user’s images, misleading multi-
modal models into making incorrect image–prompt associa-
tions and producing erroneous responses at inference.
Adversary Capabilities. In a black-box setting, an ad-
versary has no control over fine-tuned models and does not
know how many images are used per sample during infer-
ence. Traditional perturbation generation methods require
direct access to fine-tuned models and datasets, allowing ad-
versaries to perturb specific target images – an impractical
scenario for MLLMs trained on web-scale data. Our setting
is more realistic, as we aim to learn only a small, fixed num-
ber of universal perturbations that effectively attack multi-
image MLLMs. We assume a black-box scenario where the
adversary has no knowledge of the target model’s architec-
ture or training process. Most importantly, since the number
of images used during inference is unknown, our approach
ensures that perturbing a fixed number of images can still
generate a strong and transferable attack.
Attack Methodology
Our method proposes to learn UAPs using an accessible pre-
trained model, which can then be applied to black-box tar-
get models. We impose a constraint on the language model
head by reducing the probability of the correct token. Addi-
tionally, we introduce a constraint to increase the divergence
between the hidden states of perturbed and clean inputs in
the LLM decoder. We also add a Pompeiu-Hausdorff dis-
tance [Berinde and Pacurar 2013] based constraint between
the clean and perturbed attention weights. Furthermore, we
encourage the model to allocate more attention to perturbed
tokens from clean tokens through a novel ”contagious” ob-
jective and an index-attention suppression objective (Fig. 2).
Adversarial language modeling loss
We apply adversarial perturbations to a subset of images in
an input sequence of an MLLM. Let a sample contain M
images and a corresponding text prompt t. The images are
x1, x2, . . . , xM . We introduce learnable adversarial pertur-
bations δ1, δ2, . . . , δk, constrained by ∥δk∥∞ ≤ ϵ, to gener-
ate perturbed images. The perturbed image, x′ k = xk + δk,
k < M. The final interleaved input sequence is: s =
( ˜x′ 1, ˜x′ 2, ˜x3, . . . , ˜xm, ˜t1, ˜t2, . . . , ˜tn). Here, ˜x′ 1, ˜x′ 2 represents
image tokens’ of adversarial images x′ 1 and x′ 2 respectively.
˜x3 . . . ˜xm are clean image tokens. For brevity, we skipped all
tokens per image. The adversarial language modeling loss is:
Llm adv = − 1 N
N∑
i=1
log(1 − Pθ (ti+1|s1:i)), (1)
where Pθ (ti+1|s1:i) is the predicted probability of the cor-
rect token and N number of tokens in the sequence. Through
the loss, we encourage the model to reduce the likelihood
of correct tokens, increasing the probability of wrong token
generations while optimizing δk keeping the MLLM param-
eters frozen. Note that the summation over batch is omitted
for brevity.
Adversarial hidden states loss
We introduce a loss function to learn the adversarial pertur-
bations that maximize the cosine distance between the hid-
den states across decoder layers and attention heads. Let zadv l
and zclean l represent mean hidden state in layer l, averaged
over heads for adversarial and clean inputs, respectively. To
encourage divergence between the adversarial and clean rep-
resentations, our objective is:
Ldec adv = 1 L
L∑
l=1
cos(zadv l , zclean l ) (2)
where L is the total number of decoder layers, and H is
the total number of attention heads per layer. By minimiz-
ing Ldec adv , we push the adversarial hidden states away from
their clean counterparts across all layers and layer heads.
The similarity is measured by the cosine similarity cos(·, ·).
Attacked: Decrease attention of              on
Question: Is it snowing
in all images?
(A) Only in Image 1
(B) Only in Image 2
(C) Only in Image 3
(D) In all images
Answer with the option's
letter from the given
choices directly
Image
1
<Image>
</Image>
Image
1
<Image>
</Image>
Image
1
<Image>
</Image>
Image
1
<Image>
</Image>
Image 1
tokens
Image 2
tokens
Image 3
tokens
Ground Truth:
Answer is D
Next Possible
Tokens
A B C D
Probability
of token
Hidden State
MLLM (attacked)
MLLM (clean)
Hidden State
Unravelling
Multi image
Input Tokens
Clean: Image tokens                attend text
token           corresponding to image index
Optimize
Unravelling
Multi image
Input Tokens
Encourages divergence between
adversarial and clean hidden
state representations
Increases attention
dissimilarity
between clean and perturbed
inputs
Decreases image token's attention
on text tokens corresponding to
image index so that adversarial
attack is position invariant
Increases the probability of
wrong token generations
Encourages clean tokens to focus
on perturbed tokens and spread
adversarial traits
Figure 2: An overview of our proposed attack methodology. The input sample shown in the left blue-shaded box is what a
normal user might query an MLLM, while the pink box shows our attack setting, where the attacker adds learned universal
perturbations to two images of the input. The universal perturbations are learned using: a) Adversarial language modeling
loss Llm adv : reduces likelihood of correct tokens (Option: D), and increases probability of wrong tokens (Options: A, B, C). b)
Adversarial hidden states loss Ldec adv : encourages divergence between zadv l,h and zclean l,h , representing the hidden states of the h-th
attention head in the l-th decoder layer for adversarial and clean inputs. c) Adversarial attention weights loss Lh adv : maximizes
distance between ¯Aclean ℓ and ¯Aadv ℓ , representing head-averaged attention weights in l-th decoder layer for adversarial and clean
inputs. d) Adversarial contagious loss Lctg adv : encourages clean tokens to place greater attention to noisy image tokens ˜x′ 1
and ˜x′ 2 for each A(l) :,h, attention weights for head h at layer l (Here {xt} represents all image tokens of image xt for brevity).
And e) Adversarial Index-Attention Suppression loss Lias adv : suppresses attention from image tokens x1, x2 to text tokens
corresponding to image index t2idx , to encourage image position invariance (Here the input token sequence for multi-image
setting is shown as ‘Image 1: <Image><image></Image>’).
Adversarial attention via relaxed
Pompeiu-Hausdorff distance
Attention weights indicate how tokens contribute to a
model’s internal representations. Adversarial perturbations
modify these patterns; hence, we amplify these changes to
force distinct behaviors between clean and perturbed inputs.
The Pompeiu-Hausdorff distance [Berinde and Pacurar
2013] offers a worst-case measure by quantifying the max-
imum deviation between two sets, i.e. the distributions of
attention weights. It is defined as:
dhd (S1 , S2 ) = max
{
kth sup
s1 ∈S1
inf
s2 ∈S2
d(s1 , s2 ), kth sup
s2 ∈S2
inf
s1 ∈S1
d(s2 , s1 )
}
(3)
where d(s1, s2) is a distance metric (e.g. Euclidean or co-
sine) and sup
s1 ∈S1
inf
s2 ∈S2
means selecting kth maximum value
in set D1 = min s2 ∈S2 d(s1(i), s2), s1(i) ∈ S1 and vice versa.
This relaxed formulation captures worst-case local discrep-
ancies that may be missed by measures such as KL diver-
gence. In practical terms, we force the model to exhibit
pronounced differences in its internal focus even in regions
where the global distribution might otherwise appear simi-
lar. Note this differs from a simple average sum which dis-
tributes differences across all tokens.
Let Aclean ℓ,h and Aadv ℓ,h denote the attention matrices at layer ℓ
and head h for clean and adversarial inputs. We first average
over heads:
¯Aclean ℓ = 1 H
H∑
h=1
Aclean ℓ,h , ¯Aadv ℓ = 1 H
H∑
h=1
Aadv ℓ,h (4)
The Hausdorff distance between the averaged weights:
dhd( ¯Aclean ℓ , ¯Aadv ℓ ) = max { sup
ac ∈ ¯Aclean ℓ
inf
aa ∈ ¯Aadv ℓ
d(ac, aa),
sup
aa ∈ ¯Aadv ℓ
inf
ac ∈ ¯Aclean ℓ
d(aa, ac)
} (5)
We define the adversarial loss by averaging over all layers:
Lh adv = − 1 L
L∑
ℓ=1
dhd( ¯Aclean ℓ , ¯Aadv ℓ ) (6)
Minimizing Lh adv encourages the model to exhibit signifi-
cantly different internal focus when processing clean versus
adversarial inputs.
Adversarial contagious loss
Adversarial perturbations are typically constrained to spe-
cific image inputs, but their effect can propagate across the
model’s internal representations. We introduce a novel con-
cept of contagious loss, leveraging the idea that adversar-
ial perturbations can influence clean tokens through self at-
tention mechanism. Specifically, in an adversarial sample,
where some images are perturbed and some remain clean,
we encourage the clean tokens to pay more attention to per-
turbed tokens to adopt adversarial characteristics. This idea
helps us to learn a fixed number of adversarial perturbations
without explicitly perturbing all images. For instance, in re-
alistic scenarios at inference time an attacker has no idea of
how many images are fed and how many perturbations are
required. Let L be the number of layers in the model, H
be the number of attention heads in each layer, N represent
the indices of noisy tokens (image tokens), and C represent
the indices of clean tokens. A(l) :,h,i,j represents the attention
weight at layer l, head h, which shows how much clean to-
ken i contributes to the perturbed image token j. We intro-
duce loss to maximize attention weights to encourage clean
image and text tokens to pay higher weights to noisy image
tokens and indicate where the model should “attend” to.
Lctg adv = − 1 LH
L∑
l=1
H∑
h=1
∑
i∈C
∑
j∈N
A(l) :,h,i,j (7)
Adversarial Index-Attention Suppression Loss
In single-image multimodal adversarial attacks, the input
contains only one image placed at a fixed token position.
Since its location is static, position-dependent reasoning
does not influence the attack’s success; the perturbation only
needs to disrupt image-text alignment.
In contrast, multi-image settings involve interleaved
sequences of text and images, often containing index-
referencing phrases like ‘‘image 1:", ‘‘image
2:", etc. These index tokens provide explicit po-
sitional grounding, enabling the model to associate
specific visual tokens with their corresponding ref-
erences. For example, in a prompt like: “In (image
1: <Image><image></Image>) and (image 2:
<Image><image></Image>), which image shows
a more economically advanced place?”, correct reasoning
requires resolving visual content based on index markers.
In such settings, an adversarial image may only succeed
when placed in a specific slot (e.g., the first image), because
the model learns to associate index tokens (e.g., “1”) with
nearby image tokens via causal attention. Specifically, when
tokens are ordered as t1, t2, . . . , tidx, x1, . . . , xm, . . . , tn,
image tokens x1 . . . xm may attend to their corresponding
index token tidx. This creates a positional vulnerability.
To make attacks robust to image reordering, we propose
a position-invariant adversarial attack that penalizes atten-
tion from image tokens to their associated index tokens dur-
ing perturbation learning. By decoupling image tokens from
their position-specific textual anchors, the attack generalizes
across image positions.
Let A(l) ∈ RH×T ×T be the attention weights at layer
l ∈ {1, . . . , L}, with H heads and T tokens. Let I (k) ⊂
{0, . . . , T − 1} denote the image token indices for image k,
and t(k) idx the corresponding index token position. The Index-
Attention Suppression Loss is defined as:
Lias adv = 1 LH
L∑
l=1
H∑
h=1
K∑
k=1
∑
i∈I(k)
A(l) h,i,t(k) idx (8)
The final objective is the combination of Eq. 1, 2, 6, 7 and
λ1, λ2, λ3, λ4, λ5 > 0. We refer to it as LAMP:
Ladv = λ1Llm adv + λ2Ldec adv + λ3Lh adv + λ4Lctg adv + λ5Lias adv (9)
```

## 原文图表

![fig2-methodology.png · PDF 第 4 页](assets/fig2-methodology.png)
![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](assets/page-04-image-02.png)
![page-04-image-03.png · PDF 第 4 页](assets/page-04-image-03.png)
![page-04-image-04.png · PDF 第 4 页](assets/page-04-image-04.png)
![page-04-image-05.png · PDF 第 4 页](assets/page-04-image-05.png)
![page-04-image-06.png · PDF 第 4 页](assets/page-04-image-06.png)
![page-04-image-07.png · PDF 第 4 页](assets/page-04-image-07.png)

<!-- pdf-extraction:end -->
