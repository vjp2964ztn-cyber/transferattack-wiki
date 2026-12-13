---
type: Input transformation-based
title: Appendix
description: 附录含实现细节（数据与基线版本、层选择）、全量结果（表 3 的 N 扫描、表 4 的 CNN–ViT 前端响应关系、表 5 的效率）；表 3 的 SID 行与表 1 的 CWT 行逐格相同，两表对 CWT 的描述互斥。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T06:08:12+00:00'
paper_title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
section: appendix
resource: paper.pdf#page=21
sources:
- id: pdf
  resource: paper.pdf#page=21
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2511.17688v2
  title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=21)

<!-- pdf-extraction:start -->

## 原文

```text
A Implementation Details
All experiments follow the dataset specification of
TransferAttack. CWT is evaluated using the offi-
cial implementation, while DeCoWA, SIA, SID, and
OPS are adopted from the TransferAttack library
without modification. We use the repository version
available as of March 2025. Software versions, in-
cluding torchvision==0.13.1, are reported for re-
producibility.
For DiffPure, we use the official ImageNet imple-
mentation with DDPM-based purification. The in-
put adversarial images are resized from 224 × 224
to 256 × 256 before purification and resized back to
224 × 224 before classification. We set the diffusion
noise scale to t = 400, use one sampling step, and
adopt ResNet-101 as the downstream classifier. The
evaluation is conducted on 1000 images with a batch
size of 1 and a random seed of 1234.
For frontend response relation analysis, we use
1000 ImageNet validation images, with one image
from each class. For each clean image, every method
generates N = 21 transformed views. The same
transformed views are fed into ResNet-18 and ViT-
B/16, which serve as representative CNN and Trans-
former architectures. We extract frontend responses
from layer1.0.conv2 of ResNet-18 and blocks.0 of
ViT-B/16. For each image and method, we construct
the CNN and ViT T-FRDMs defined in Section 3.6,
and compute one Gap and one Corr value. Gap Mean
and Corr Mean are obtained by averaging the corre-
sponding values over all 1000 images. All methods
use the same clean images, number of transformed
views, and random seed.
B Full Results under Different
Number Scales
This section provides the complete numerical results
for the number-scale experiment discussed in Sec. 4.2.
We evaluate all input transformation-based attacks
under the same set of transformed-view numbers,
namely N ∈ {10, 17, 21, 26, 37, 101}. All methods
use ResNet-18 as the white-box source model and
are evaluated on twelve target models, including both
CNN and Transformer-based architectures.
The complete table shows the detailed attack suc-
cess rates corresponding to the trend visualization
in Fig. 4. Overall, increasing N tends to improve
transferability, but the degree of improvement varies
across different transformation methods. This sup-
ports the need to control the implicit ensemble size
when comparing input transformation-based attacks.
Under the same number scales, FRO consistently
achieves strong performance across both CNN and
Transformer-based target models, confirming the ef-
fectiveness and scalability of the proposed transfor-
mation operators.
C Frontend Response Relation
Analysis
This experiment examines whether transformation-
induced frontend response relations in a CNN source
model are preserved in a heterogeneous ViT fron-
tend. Following Section 3.6, we generate transformed
views for 1000 ImageNet images and feed the same
views into the frontend of ResNet-18 and an early
block of ViT-B/16. We then construct the corre-
sponding transformation-induced frontend response
dissimilarity matrices and compare them using Gap
and Corr. Gap Mean reflects the average discrepancy
between CNN and ViT response relations, while Corr
Mean measures whether the relative relation struc-
ture among different transformed-view pairs is pre-
served.
FRO achieves the lowest Gap Mean of 0.0550. SID
obtains the second-lowest Gap Mean of 0.1020. Com-
pared with SID, FRO reduces the average frontend
21
Table 3: Attack success rates (%) of different methods under different number scales.
N method ResNet-18 ⇒ RN-18 RN-50 RN-101 VGG-16 RegX-50 Inc-v3 Inc-v4 ViT PiT Vis. Swin CaiT
10
SIA 100 88.4 80.5 98.4 86.1 87.0 89.6 40.0 52.2 72.2 73.4 54.0
DeCoWA 99.7 80.4 74.8 95.5 78.7 86.7 87.5 47.3 52.0 68.6 70.8 56.3
OPS 99.5 79.8 75.2 95.2 79.9 88.7 88.8 48.0 51.6 65.3 70.0 55.0
CWT 100 91.0 86.8 99.2 90.5 94.4 93.5 53.0 61.2 79.4 79.7 65.1
SID 100 89.7 86.7 98.1 89.2 93.2 94.5 55.6 63.0 78.8 80.3 65.9
FRO 100 91.8 88.8 99.0 92.0 94.1 95.2 63.0 71.4 84.3 84.7 73.5
17
SIA 100 90.9 86.1 99.1 89.7 89.6 92.9 45.2 57.8 75.8 76.5 57.5
DeCoWA 99.9 84.3 81.0 97.0 83.9 90.2 90.4 53.6 59.2 73.6 74.9 62.6
OPS 99.9 85.6 83.4 96.6 86.2 93.5 93.6 55.5 59.9 73.0 75.8 64.4
CWT 100 92.8 89.6 99.3 92.7 94.8 95.2 57.7 68.1 83.2 83.5 70.3
SID 100 92.2 90.4 98.7 92.0 95.7 96.3 60.3 66.6 84.1 83.1 71.8
FRO 100 94.7 92.1 99.4 93.2 96.7 96.7 66.1 76.3 88.8 88.2 77.6
21
SIA 100 92.3 87.1 99.2 90.7 90.8 93.3 47.0 58.7 76.5 77.1 59.8
DeCoWA 99.9 85.8 82.0 98.0 84.9 90.6 91.4 53.7 60.0 75.0 76.5 64.1
OPS 99.9 87.5 84.6 96.7 87.6 94.7 94.8 58.3 62.1 75.9 79.0 67.4
CWT 100 94.2 90.8 99.3 92.9 95.2 95.6 58.7 68.2 84.9 83.0 71.0
SID 100 93.2 90.3 99.0 93.0 96.2 96.9 62.2 68.2 83.7 83.8 72.0
FRO 100 95.6 92.4 99.5 94.1 96.3 96.8 69.1 76.4 89.9 90.0 78.9
26
SIA 100 92.3 88.5 99.4 91.8 91.2 93.1 48.3 58.9 78.6 79.4 61.6
DeCoWA 99.9 86.8 82.5 98.5 86.3 91.8 93.5 56.4 62.6 77.5 79.7 65.3
OPS 99.9 89.1 88.1 97.9 89.3 95.5 95.4 59.9 64.7 79.6 80.7 70.9
CWT 100 94.3 90.9 99.5 93.8 95.5 96.2 59.3 70.4 85.1 84.3 72.4
SID 100 93.9 92.0 99.0 94.3 96.4 97.3 65.2 69.6 85.6 85.6 73.9
FRO 100 95.8 93.3 99.5 95.1 97.0 97.1 70.4 77.2 90.3 90.4 80.4
37
SIA 100 93.8 90.5 99.3 92.6 92.7 94.2 50.5 62.4 80.2 80.7 63.0
DeCoWA 100 88.2 85.0 98.9 88.5 93.4 93.6 59.0 66.2 80.0 78.7 68.8
OPS 100 90.2 89.5 98.1 91.2 96.2 96.2 64.9 68.1 82.9 84.8 74.0
CWT 100 95.5 93.0 99.5 94.7 96.5 96.5 61.6 71.5 87.3 87.2 74.2
SID 100 94.1 93.0 99.2 94.5 96.2 98.2 66.3 71.4 86.9 87.2 75.8
FRO 100 96.4 94.3 99.6 95.8 97.6 97.3 71.6 79.9 91.4 91.8 82.1
101
SIA 100 94.9 92.3 99.4 94.7 93.7 94.8 51.9 65.4 83.8 84.3 66.2
DeCoWA 100 91.0 90.8 99.2 91.3 94.8 96.2 65.3 70.0 84.8 84.6 72.7
OPS 100 94.0 94.4 99.2 95.2 98.4 97.8 75.3 77.1 88.7 88.3 82.6
CWT 100 96.6 94.0 99.6 96.2 96.6 97.5 65.4 74.7 89.3 88.1 77.9
SID 100 96.2 94.8 99.4 96.1 97.6 98.4 71.3 74.8 89.9 89.3 79.2
FRO 100 97.6 96.4 99.8 96.8 98.3 98.1 76.1 82.9 93.4 95.0 85.0
response-relation discrepancy between CNN and ViT
by approximately 46.1%. Meanwhile, FRO achieves
a Corr Mean of 0.9173, which is close to the highest
result of 0.9280 obtained by OPS.
The comparison between Gap and Corr further
shows that these two metrics capture complementary
aspects. OPS and CWT achieve high Corr Mean val-
ues of 0.9280 and 0.9187, respectively, but their Gap
22
Table 4: CNN–ViT frontend response relation results
over 1000 ImageNet images. A lower Gap Mean and
a higher Corr Mean indicate better performance.
Method Gap Mean ↓ Corr Mean ↑
FRO 0.0550 0.9173
SID 0.1020 0.8559
SIA 0.1158 0.8018
OPS 0.1263 0.9280
CWT 0.1340 0.9187
DeCoWA 0.1927 0.8703
Mean values are 0.1263 and 0.1340, both substan-
tially higher than that of FRO. SID exhibits a differ-
ent behavior: although its Gap Mean is the second
lowest, its Corr Mean is only 0.8559. Overall, FRO
achieves the best balance between reducing relation-
value discrepancy and preserving response-relation
structure.
D Efficiency: Runtime and
GPU Memory
We evaluate practical efficiency using average time
per image and peak GPU memory under different
sampling budgets N . The results are summarized
in Table 5.
As N increases, the runtime of all methods in-
creases because more transformed views require ad-
ditional forward and backward evaluations. FRO
consistently achieves the shortest runtime across all
sampling budgets. At N = 101, FRO requires 1.85
seconds per image, compared with 2.11 seconds for
SIA, 3.08 seconds for CWT, and substantially longer
runtimes of 9.50, 24.0, and 39.52 seconds for OPS,
DeCoWA, and SID, respectively. This result indi-
cates that FRO introduces limited additional com-
putational overhead and remains efficient even under
a relatively large sampling budget.
Peak GPU memory is strongly influenced by the
implementation strategy and does not necessarily in-
crease proportionally with runtime. FRO, SIA, and
CWT process transformed views in parallel, resulting
in increased memory consumption as N grows. In
contrast, OPS, DeCoWA, and SID maintain nearly
constant peak memory because their released imple-
mentations process transformed views largely in a se-
rial manner, thereby trading memory efficiency for
considerably longer runtime. Overall, FRO provides
the most favorable runtime performance while main-
taining memory consumption comparable to other
batch-parallel transformation methods.
23
Table 5: Runtime (seconds per image) and peak GPU memory (MB) under different sampling budgets N .
N = 10 N = 17 N = 21 N = 26 N = 37 N = 101
Method Time Mem Time Mem Time Mem Time Mem Time Mem Time Mem
SIA 0.2632 2200 0.3704 2530 0.4320 2678 0.5405 2822 0.7692 3500 2.11 5662
DeCoWA 2.42 2154 3.92 2154 4.724 1844 6.10 2154 8.56 2154 24.0 2154
OPS(10,5,4) 0.9615 1860 1.60 1880 2.022 1884 2.56 1886 3.34 1874 9.50 1892
CWT 0.3509 2214 0.5556 2544 0.6667 2706 0.7692 2846 1.09 3532 3.08 5740
SID 3.73 1856 6.49 1866 8.23 1866 10.19 1868 14.28 1868 39.52 1868
FRO 0.2128 2198 0.3226 2530 0.3860 2678 0.4505 2822 0.6667 3504 1.85 5660
24
CNN T-FRDM ViT T-FRDM GAPTransformed views
FRO
OPS
SID
DeCo
WA
CWT
SIA
V iTR
CNNR
Figure 7: Qualitative comparison of transformed views and transformation-induced frontend response rela-
tions for different methods on a representative ImageNet image. Each row corresponds to one transformation
method, while the columns show representative transformed views, the CNN T-FRDM, the ViT T-FRDM,
and their element-wise absolute gap, respectively. All CNN and ViT T-FRDMs share the same color scale,
whereas all GAP maps share another common color scale. Darker values in the GAP column indicate smaller
response-relation discrepancies between the CNN and ViT frontends.
25
```

## 原文图表

![page-25-image-01.png · PDF 第 25 页](assets/page-25-image-01.png)
![page-25-image-02.png · PDF 第 25 页](assets/page-25-image-02.png)
![page-25-image-03.png · PDF 第 25 页](assets/page-25-image-03.png)
![page-25-image-04.png · PDF 第 25 页](assets/page-25-image-04.png)
![page-25-image-05.png · PDF 第 25 页](assets/page-25-image-05.png)
![page-25-image-06.png · PDF 第 25 页](assets/page-25-image-06.png)
![page-25-image-07.png · PDF 第 25 页](assets/page-25-image-07.png)
![page-25-image-08.png · PDF 第 25 页](assets/page-25-image-08.png)
![page-25-image-09.png · PDF 第 25 页](assets/page-25-image-09.png)
![page-25-image-10.png · PDF 第 25 页](assets/page-25-image-10.png)
![page-25-image-11.png · PDF 第 25 页](assets/page-25-image-11.png)
![page-25-image-12.png · PDF 第 25 页](assets/page-25-image-12.png)
![page-25-image-13.png · PDF 第 25 页](assets/page-25-image-13.png)
![page-25-image-14.png · PDF 第 25 页](assets/page-25-image-14.png)
![page-25-image-15.png · PDF 第 25 页](assets/page-25-image-15.png)
![page-25-image-16.png · PDF 第 25 页](assets/page-25-image-16.png)
![page-25-image-17.png · PDF 第 25 页](assets/page-25-image-17.png)
![page-25-image-18.png · PDF 第 25 页](assets/page-25-image-18.png)
![page-25-image-19.png · PDF 第 25 页](assets/page-25-image-19.png)
![page-25-image-20.png · PDF 第 25 页](assets/page-25-image-20.png)
![page-25-image-21.png · PDF 第 25 页](assets/page-25-image-21.png)
![page-25-image-22.png · PDF 第 25 页](assets/page-25-image-22.png)
![page-25-image-23.png · PDF 第 25 页](assets/page-25-image-23.png)
![page-25-image-24.png · PDF 第 25 页](assets/page-25-image-24.png)
![page-25-image-25.png · PDF 第 25 页](assets/page-25-image-25.png)
![page-25-image-26.png · PDF 第 25 页](assets/page-25-image-26.png)

<!-- pdf-extraction:end -->
