---
type: Input transformation-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-11T06:59:13+00:00'
paper_title: Boosting Adversarial Transferability Against Defenses via Multi-Scale Transformation
section: method
resource: paper.pdf#page=4
sources:
- id: pdf
  resource: paper.pdf#page=4
  title: 原始 PDF
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=4)

<!-- pdf-extraction:start -->

## 原文

```text
3 Methodology
3.1 Motivation
Adversarial attacks in existing research generally focus on single-scale features, with
limited attention given to the integration of global and local information across different
scales. Drawing inspiration from the human visual system that excels at integrating
multi-scale information, we propose a new segmented Gaussian pyramid (SGP) attack
method. The proposed method leverages the multi-scale properties of input examples
to enhance the generalization of perturbations, making them more effective across di-
verse models and scenarios. As pointed out in the previous study [15], a deeper com-
prehension of both global and local features in input examples significantly improves
the cross-model transferability of adversarial examples, which serves as the core moti-
vation behind our method.
As mentioned earlier, a total of seven examples can be constructed via the three-
layer SGP, including one original example and six multi-scale examples, as shown in
Fig. 1(a)-Fig. 1(g). We show the attention heatmaps of the Inc-v3 model for these ex-
amples in Fig. 2, to represent the discriminative regions used for predictions. Please
note that to ensure compatibility when feeding the six multi-scale examples into the
model, we resize them to match the dimensions of the original example. Fig. 2(a) dis-
plays the heatmap corresponding to the initial input (i.e., Fig. 1(a)). Fig. 2(b)-Fig. 2(d)
represent the heatmaps for the examples depicted in the second layer (i.e., Fig. 1(b)-
Fig. 1(d)), and Fig. 2(e)-Fig. 2(g) illustrate the heatmaps for the examples in the third
layer (i.e., Fig. 1(e)-Fig. 1(g)), respectively. As seen, the salient region undergoes a
slight displacement, suggesting that the model adaptively reorients its focus when pre-
dicting multi-scale examples. Meanwhile, with an increasing number of pyramid layers,
the regions covered by the attention heatmap progressively expand, meaning the model
can capture more global and local features across multi-scale examples. This improve-
ment enhances the capacity of the model to understand complex data, which can be
leveraged to develop more effective adversarial perturbations.

Fig. 2. Attention heatmaps of SGP-Generated images on Inc-v3 using Grad-CAM. Segmented
Gaussian Pyramid.
Boosting Adversarial Transferability Against Defenses via Multi-Scale Transformation 5
3.2 Segmented Gaussion Pyramid
Let 𝑥 represent an original image and 𝑦 denote its corresponding ground-truth label.
The network parameters are denoted by 𝜃, and the loss function is represented as
𝐽(𝑥; 𝑦; 𝜃). The objective of generating an adversarial example 𝑥𝑎𝑑𝑣 is to maximize the
loss function 𝐽(𝑥 + 𝑟; 𝑦; θ) , subject to the constraint that the adversarial example
𝑥𝑎𝑑𝑣 = 𝑥 + 𝑟  remains visually similar to the original image 𝑥 while ensuring that the
predicted label 𝑦𝑝𝑟𝑒 ≠ 𝑦. In this work, we utilize the 𝑙∞-norm to quantify the percep-
tibility of the adversarial perturbations, constrained by ||𝑟||∞ ≤  𝜀
 The essence of our proposed SGP is the construction of a Gaussian pyramid that
augments the input example across various scales. This approach diversifies the input
data by generating multi-scale examples, which can be viewed as an input transfor-
mation strategy. In our SGP, each layer involves two fundamental operations, namely,
filtering and sampling. The image is first smoothed with a Gaussian kernel, and then
three multi-scale examples are generated through various sampling schemes, i.e.,
row&column sampling, row-only sampling, and column-only sampling. Different from
the traditional Gaussian pyramid that only generates a single-resolution image per layer,
our method produces three different resolutions at each layer. The diversity of input
example can be further enhanced, which allows the model to capture a wider range of
features at different scales.
Without loss of generality, we assume that the current iteration is the 𝑡-th iteration,
the input example is 𝑥𝑡 𝑎𝑑𝑣, and the crafted adversarial example is 𝑥𝑡+1 𝑎𝑑𝑣. The proposed
SGP performs the multi-scale transformation operation on the input example 𝑥𝑡 𝑎𝑑𝑣 to
construct a series of multi-scale examples. In the filtering stage, we first smooth the
example 𝑥[𝑖] (where 𝑥[𝑖] is defined below) using a Gaussian kernel 𝐾 to reduce high-
frequency noise and enhance the relevant features. This process is carried out as fol-
lows,
𝐾 = 1 256 ∗
[



 1 4 6 4 1 4 16 24 16 4
6 24 36 24 6
4 16 24 16 4
1 4 6 4 1]




 (1)
𝑥[𝑖 + 1] = 𝑥[𝑖] ∗ 𝐾 (2)
where ∗ denotes the convolution operation, 𝑖 denotes the 𝑖-th layer in SGP, and 𝑚 is a
hyper-parameter that represents the total number of pyramid layers. When 𝑖 = 1, 𝑥[1]
is the input example 𝑥𝑡 𝑎𝑑𝑣 at the 𝑡-th iteration,  i.e., 𝑥[1] = 𝑥𝑡 𝑎𝑑𝑣; when 𝑖 > 1, 𝑥[𝑖] is
the image obtained by row&column sampling of the previous layer 𝑥[𝑖 − 1] (i.e.,
𝑥[𝑖 − 1] ↓𝑟&𝑐, please refer to the sampling operation below). For example, at the third
layer, we perform Gaussian filtering on the image obtained through row&column sam-
pling (i.e., Fig. 1(b)).
In the sampling phase, three downsampling schemes, namely row&column sampling
↓𝑟&𝑐, row-only sampling ↓𝑟, and column-only sampling ↓𝑐, are chosen to perform odd
6  Z. Guo, C. Wan, Y. Zheng, H. Kuang, X. Lu
row and odd column sampling operations on the Gaussian-filtered example 𝑥[𝑖 + 1],
as follows,
𝒯[𝑖 + 1, 𝑗] = {
𝑥[𝑖 + 1] ↓𝑟&𝑐   𝑖𝑓  𝑗 = 1
𝑥[𝑖 + 1] ↓𝑟       𝑖𝑓  𝑗 = 2
𝑥[𝑖 + 1] ↓𝑐       𝑖𝑓  𝑗 = 3
 (3)
where 𝑗 = 1, 2, and 3 denote row&column sampling ↓𝑟&𝑐, row-only sampling ↓𝑟, and
column-only sampling ↓𝑐, respectively. 𝒯[𝑖 + 1, 𝑗] denotes the set of augmented exam-
ples obtained by sampling 𝑥[𝑖 + 1] using the 𝑗-th scheme for the (𝑖 + 1)-th pyramid
layer, 0 ≤ 𝑖 ≤ 𝑚 − 1, and 𝑚 represents the total number of pyramid layers. When
𝑚 = 1, there is only one example, namely the input example 𝑥𝑡 𝑎𝑑𝑣. When 𝑚 > 1, three
augmented examples are constructed at each pyramid layer, and there are 3𝑚 − 2
multi-scale examples in total, including one input example and 3(𝑚 − 1) augmented
examples.
3.3 Attack Method
In this part, we illustrate how multi-scale examples can be utilized to determine the
perturbations added to the current example 𝑥𝑡 𝑎𝑑𝑣. To ensure model compatibility, the
dimensions of the multi-scale examples are adjusted same as the original image. Then,
we feed the multi-scale examples into the model and compute the gradient of the loss
function with respect to each scale separately. These individual gradients are averaged
to derive a composite gradient, as fallows,
𝑔̅𝑡 = {
∇𝑥𝑡 𝑎𝑑𝑣𝐽(𝑥𝑡 𝑎𝑑𝑣; 𝑦; 𝜃)                                       𝑖𝑓  𝑚 = 1
1
3𝑚 − 2 (∇𝑥𝑡 𝑎𝑑𝑣𝐽(𝑥𝑡 𝑎𝑑𝑣; 𝑦; 𝜃) + 𝐺𝑡)         𝑖𝑓  𝑚 > 1  (4)
where ∇𝑥𝑡 𝑎𝑑𝑣𝐽(𝑥𝑡 𝑎𝑑𝑣; 𝑦; θ) represents the gradient of the loss function with respect to the
input example 𝑥𝑡 𝑎𝑑𝑣 , 𝐺𝑡 = ∑ ∑ ∇𝑥𝑡 𝑎𝑑𝑣3 𝑗=1 𝑚 𝑖=2 𝐽(𝑅(𝒯[𝑖, 𝑗]); 𝑦; θ) denotes the accumula-
tion of the gradient of the loss function with respect to all augmented examples, and
𝑅(⋅) denotes the resize operation. According to the composite gradient 𝑔̅𝑡 obtained in
Eq. (4), we can determine the adversarial perturbations that are added to the current
example 𝑥𝑡 𝑎𝑑𝑣 to craft the adversarial example 𝑥𝑡+1 𝑎𝑑𝑣.
In practice, the composite gradient 𝑔̅𝑡 can be readily introduced into most existing
adversarial attacks to form a series of advanced methods. We summarize the algorithm
of SGP integrated into MI-FGSM (denoted as SGP without ambiguity in the following)
in Algorithm 1. If the number of pyramid layers 𝑚 = 1, SGP degenerates to MI-FGSM.
In our proposed SGP, we need to calculate the gradient of the loss function with respect
to (3𝑚 − 2) multi-scale examples at each iteration. Thus, the number of gradient cal-
culations for generating the adversarial examples 𝑥𝑡 𝑎𝑑𝑣 is (3𝑚 − 2) ∗ 𝑇 in total. Since
multi-scale examples are used to determine the added perturbation in SGP, the trans-
ferability can be significantly improved, as demonstrated by our extensive experimental
results.
Boosting Adversarial Transferability Against Defenses via Multi-Scale Transformation 7

Algorithm 1 Segmented Gaussian Pyramid
Input: A classifier 𝑓 with loss function 𝐽; a benign example 𝑥 with ground-truth label 𝑦; the
maximum perturbation ϵ; number of iterations 𝑇; decay factor μ; number of pyramid layers
𝑚
Output: An adversarial example 𝑥𝑎𝑑𝑣
1: Let 𝛼 =
𝜖
𝑇; 𝑔0 = 0; 𝑔̅0 = 0; 𝑥0 𝑎𝑑𝑣 = 𝑥
2: for 𝑡 =  0 to 𝑇 − 1 do
3:      Construct the multi-scale examples by Eq. (3)
4:      Calculate the composite gradient 𝑔̅𝑡 by Eq. (4)
5:      Update the enhanced momentum 𝑔𝑡+1:
                   𝑔𝑡+1 = 𝜇 ⋅ 𝑔𝑡 +
𝑔̅𝑡
|𝑔̅𝑡|1

6:      Update 𝑥𝑡+1 𝑎𝑑𝑣 by applying the gradient sign:
                𝑥𝑡+1 𝑎𝑑𝑣 = 𝑥𝑡 𝑎𝑑𝑣 + 𝛼 ⋅ sign(𝑔𝑡+1)
7: end for
8: return 𝑥𝑎𝑑𝑣 = 𝑥𝑇 𝑎𝑑𝑣
```

<!-- pdf-extraction:end -->
