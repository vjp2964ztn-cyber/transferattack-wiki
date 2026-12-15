---
type: Gradient-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: deepseek-v4.1-flash/agent
  at: '2026-12-07T13:28:44+00:00'
paper_title: Explaining and Harnessing Adversarial Examples
section: related-work
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
methods that can succesfully train more nonlinear models.
2 R ELATED WORK
Szegedy et al. (2014b) demonstrated a variety of intriguing properties of neural networks and related
models. Those most relevant to this paper include:
• Box-constrained L-BFGS can reliably ﬁnd adversarial examples.
• On some datasets, such as ImageNet (Deng et al., 2009), the adversarial examples were so
close to the original examples that the differences were indistinguishable to the human eye.
• The same adversarial example is often misclassiﬁed by a variety of classiﬁers with different
architectures or trained on different subsets of the training data.
1
arXiv:1412.6572v3  [stat.ML]  20 Mar 2015
Published as a conference paper at ICLR 2015
• Shallow softmax regression models are also vulnerable to adversarial examples.
• Training on adversarial examples can regularize the model—however, this was not practical
at the time due to the need for expensive constrained optimization in the inner loop.
These results suggest that classiﬁers based on modern machine learning techniques, even those
that obtain excellent performance on the test set, are not learning the true underlying concepts that
determine the correct output label. Instead, these algorithms have built a Potemkin village that works
well on naturally occuring data, but is exposed as a fake when one visits points in space that do not
have high probability in the data distribution. This is particularly disappointing because a popular
approach in computer vision is to use convolutional network features as a space where Euclidean
distance approximates perceptual distance. This resemblance is clearly ﬂawed if images that have an
immeasurably small perceptual distance correspond to completely different classes in the network’s
representation.
These results have often been interpreted as being a ﬂaw in deep networks in particular, even though
linear classiﬁers have the same problem. We regard the knowledge of this ﬂaw as an opportunity to
ﬁx it. Indeed, Gu & Rigazio (2014) and Chalupka et al. (2014) have already begun the ﬁrst steps
toward designing models that resist adversarial perturbation, though no model has yet succesfully
done so while maintaining state of the art accuracy on clean inputs.
```

<!-- pdf-extraction:end -->
