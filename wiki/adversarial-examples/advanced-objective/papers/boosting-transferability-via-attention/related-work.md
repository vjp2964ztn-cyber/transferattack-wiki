---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-19T13:19:35+00:00'
paper_title: Boosting the Transferability of Adversarial Samples via Attention
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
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
According to the knowledge of attackers, there are gen-
erally two categories of threat models in the literature [3].
One is white-box settings where attackers acquire full ac-
cess to the victim model, for example, the model architec-
ture and parameters. The other one is black-box settings
where adversaries only obtain query access, namely, image
input uploading and prediction output downloading. Under
both scenarios, attackers aim to synthesize adversarial sam-
ples to mislead learning algorithms by perturbing legitimate
1162
images in a human-unnoticeable manner. Corresponding
to the setting that they are tailored for, attacks are coined
white-box attacks and black-box ones [3].
The white-box attack enjoys great popularity among
early work on attacking DNNs [36, 9, 18, 5]. Different from
the process of model training, they feature an optimization
in input space to elevate training loss. Fast gradient sign
method (FGSM) alters clean seed images by taking one step
along with the sign of the gradient of the model loss func-
tion [9]. Its successor, basic iterative method (BIM), itera-
tively applies FGSM perturbations of smaller magnitude to
improve attack success rates [18]. Projected gradient de-
scent (PGD) extends BIM with random start to diversify the
synthesized adversarial instances [22]. Carlini and Wag-
ner attacks (C&W) devise a novel attack object to absorb
the perturbation budget constraint [5], which also admits
the employment of sophisticated optimizers like Adam [17]
during the search for deceptive noises. Jacobian-based
Saliency Map Attack (JSMA) [25] is tailored for seeking
the adversarial noise with the minimal l0 norm. Therefore,
it proposes to prioritize the modiﬁcation of the most impor-
tant image pixels to model decisions.
However, white-box attacks hardly reﬂect the threat to
models in practice since only query access is allowed in
most realistic cases. Therefore, black-box attacks have at-
tracted increasing attention recently. There are roughly two
sorts of black-box attacks according to the mechanism they
adopt. One is query-based [24, 2, 10], and the other one is
transfer-based [41, 39, 8, 21, 23].
Query-based black-box attacks can settle the suscepti-
ble direction of the victim model as per the response of
the target model to given inputs [10]. Alternatively, attack-
ers can approximate the loss gradient of the target model
through training a local replica [24] or ﬁnite difference tech-
niques [2]. However, such attacks usually require excessive
queries before a successful trial and thus have limited appli-
cability in practice [8].
Transfer-based black-box attacks are motivated by the
transferability of adversarial samples across different mod-
els. Concretely, attackers ﬁrst launch attacks on off-the-
shelf local models to which they have white-box access.
Then the deceptive samples are directly transferred to fool
the remote victim model. Therefore, attackers can apply
any white-box attack algorithm in this task, such as FGSM
and BIM. Unfortunately, such a straightforward strategy
frequently suffers from overﬁtting to speciﬁc weaknesses
of local source models and manifesting limited success. We
show that by introducing regularizers into the optimization
process of adversarial samples, we can signiﬁcantly im-
prove the performance of such transfer-based black-box at-
tacks.
There also exist two sorts of methods to promote ad-
versarial transferability. Ensemble-based mechanisms of-
ten require the deduced distortion to remain harmful for
an ensemble of models [21, 32] or images [39, 8, 23].
More related to our work is the regularization-based ap-
proach: transferable adversarial perturbation (TAP) intro-
duced by [41]. TAP injects two regularization terms into
the vanilla training loss function of the model to guide the
search of adversarial manipulations, which alleviates the is-
sue of vanishing gradient and reduces the variations of re-
sultant adversarial samples. We reveal that different mod-
els share similar attention when making correct predictions.
Therefore, we can exploit this property to boost the trans-
ferability of malicious images.
There is a huge body of parallel proposals to enhance the
robustness of deep models. Unfortunately, defenders appear
to lag far behind in the arms race against adversaries due to
the prevailing reactive defense methodology [3]. Failed at-
tempts include pre-processing the input images to diminish
malicious noises [11, 1], defensive distillation to mask gra-
dients [26, 6], and feature squeezing to detect adversarial
samples [40, 14, 38]. Adversarial training arguably remains
the most effective and promising defense to date, where de-
fenders proactively craft deceptive images for their model
and augment the clean training data with such instances to
train the model [9, 22, 20]. Moreover, exploiting the ma-
licious examples tailored for diverse hold-out models can
further strengthen defense and confer robustness to transfer-
based black-box attacks [37]. Therefore, we also employ
state-of-the-art adversarial trained models to investigate the
performance of our strategy against defended models.
```

<!-- pdf-extraction:end -->
