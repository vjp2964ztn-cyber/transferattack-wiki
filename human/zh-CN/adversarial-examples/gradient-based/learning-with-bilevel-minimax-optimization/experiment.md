# 4 实验

[中文目录](index.md) · [原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=8)

## 4.1 实验设置与结果

**数据集与模型**。实验在 ImageNet（分类）以及 Cityscapes 和 ADE20K（分割）上进行。分类以 ResNet-50 为代理模型。10 个受害模型包括 4 个 CNN（[1]–[4]：IncRes-v2、MobileNet、PNASNet、SENet）、3 个鲁棒集成（[5]–[7]：Inc-v3ens3、Inc-v3ens4、IncRes-v2ens）、3 个 Transformer（[8]–[10]：ViT、Visformer、Swin）。Inception-v3 用作 MBA 的集成模型与 BMAT 的伪代理。分割使用 MMSegmentation，每个数据集含 10 个受害模型：8 个基于 CNN 的模型（FCN、UPerNet、PSANet、ISANet、DLV3-R50/R101、PSP-R50/R101）与 2 个基于 Transformer 的模型（Segformer、Setr）。GCNet 类似地用作 EBAD 与 BMAT 的（伪代理）模型。

**基线与评测指标**。分类报告 ASR（↑），分割报告 mIoU（↓）。考虑 12 个主流攻击者：标准 PGD、基于模型的 SGM 与 Ghost、基于输入变换的 SI/DI/TI、基于动量的 MI/VMI/GMI/RAP、基于集成的 MBA、基于初始化学习的 BETAK、以及基于代理适配的 DRA 与 FAUG。分割还额外包括基于动量的 NI、SegPGD、基于集成的 EBAD 与 CosPGD。这些基线覆盖多种类别以确保评测全面。

### 表 1：BMAT 与 9 种主流攻击方法组合的 ASR 结果

表头说明：代理为 ResNet-50 backbone、ImageNet 数据集、ASR ↑。[1]–[7] 为 CNN 类受害模型、[8]–[10] 为 Transformer 类受害模型。增益在 (0,5] 内标浅蓝、>5 标深蓝（译本不保留底色）。左半为 CNN 类基础攻击（PGD/MI/VMI 为基座），右半为输入变换类基础攻击（SI/TI/DI 为基座）；每个基础攻击下有 N/A（无 IP）行与 Ours（BMAT）行，以及 SGM/Ghost/MBA 三种集成变体。

| 基础攻击 | 变体 | [1] IncRes-v2 | [2] MobileNet | [3] PNASNet | [4] SENet | [5] ens3 | [6] ens4 | [7] ens | [8] ViT | [9] Visformer | [10] Swin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PGD | N/A | 13.64 | 36.58 | 13.28 | 16.84 | 10.34 | 9.38 | 5.58 | 4.22 | 11.04 | 12.80 |
| PGD | Ours | 20.12 | 47.52 | 20.40 | 24.06 | 14.04 | 13.08 | 7.62 | 5.76 | 15.46 | 16.28 |
| PGD | SGM | 20.06 | 55.74 | 21.92 | 29.94 | 13.86 | 12.68 | 7.62 | 8.06 | 21.36 | 24.18 |
| PGD | Ours(SGM) | 27.86 | 63.36 | 29.50 | 37.34 | 18.32 | 16.18 | 10.06 | 9.62 | 26.00 | 27.44 |
| PGD | Ghost | 13.92 | 41.64 | 14.12 | 19.16 | 11.04 | 10.54 | 6.18 | 4.60 | 12.56 | 13.86 |
| PGD | Ours(Ghost) | 21.18 | 51.94 | 21.48 | 26.74 | 14.86 | 13.36 | 8.04 | 5.82 | 15.94 | 17.52 |
| PGD | MBA | 15.34 | 57.22 | 14.04 | 20.40 | 11.10 | 10.26 | 6.26 | 3.78 | 12.22 | 13.28 |
| PGD | Ours(MBA) | 20.98 | 64.26 | 19.90 | 25.96 | 15.52 | 13.30 | 8.56 | 4.62 | 15.20 | 15.52 |
| MI | N/A | 22.02 | 49.70 | 22.92 | 30.24 | 15.88 | 14.46 | 8.82 | 7.54 | 18.40 | 18.92 |
| MI | Ours | 34.78 | 61.50 | 34.84 | 38.66 | 25.92 | 22.62 | 14.72 | 10.14 | 23.98 | 24.34 |
| MI | SGM | 28.76 | 66.00 | 31.64 | 41.40 | 19.62 | 17.44 | 11.30 | 11.60 | 28.38 | 28.90 |
| MI | Ours(SGM) | 38.74 | 72.96 | 40.36 | 47.30 | 27.44 | 23.96 | 16.02 | 13.14 | 32.22 | 32.64 |
| MI | Ghost | 23.60 | 56.20 | 24.70 | 34.10 | 17.24 | 15.24 | 9.62 | 7.44 | 20.30 | 20.04 |
| MI | Ours(Ghost) | 38.72 | 68.58 | 38.66 | 43.82 | 28.40 | 24.36 | 16.14 | 10.12 | 26.34 | 26.44 |
| MI | MBA | 28.34 | 76.52 | 28.98 | 36.48 | 21.10 | 17.62 | 11.70 | 6.58 | 20.82 | 20.62 |
| MI | Ours(MBA) | 39.54 | 80.66 | 37.90 | 43.02 | 30.74 | 26.84 | 17.36 | 9.18 | 25.52 | 24.66 |
| VMI | N/A | 31.04 | 60.16 | 33.62 | 39.94 | 23.12 | 20.88 | 14.02 | 10.74 | 25.62 | 26.14 |
| VMI | Ours | 44.06 | 69.46 | 44.46 | 47.02 | 33.28 | 29.42 | 20.14 | 13.08 | 31.42 | 31.10 |
| VMI | SGM | 38.36 | 74.46 | 42.34 | 50.34 | 27.70 | 24.36 | 16.16 | 15.32 | 36.38 | 37.12 |
| VMI | Ours(SGM) | 48.70 | 78.80 | 49.88 | 54.74 | 36.16 | 31.08 | 21.42 | 16.60 | 39.56 | 40.22 |
| VMI | Ghost | 32.50 | 65.82 | 35.10 | 42.54 | 24.86 | 21.42 | 14.56 | 10.38 | 26.74 | 27.02 |
| VMI | Ours(Ghost) | 47.16 | 73.72 | 47.34 | 50.44 | 35.86 | 30.44 | 20.26 | 12.86 | 33.48 | 33.00 |
| VMI | MBA | 33.50 | 81.56 | 34.80 | 40.70 | 25.96 | 22.44 | 14.74 | 8.22 | 24.72 | 24.98 |
| VMI | Ours(MBA) | 42.50 | 82.26 | 40.84 | 44.94 | 33.52 | 29.12 | 18.70 | 10.00 | 27.10 | 26.56 |

右半（以输入变换类为基础攻击，同一张表的另 6 组）：

| 基础攻击 | 变体 | [1] | [2] | [3] | [4] | [5] | [6] | [7] | [8] | [9] | [10] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SI | N/A | 17.08 | 46.26 | 17.76 | 22.84 | 13.28 | 11.42 | 6.84 | 5.56 | 15.26 | 16.32 |
| SI | Ours | 23.78 | 55.18 | 23.92 | 30.28 | 16.60 | 14.02 | 8.38 | 6.50 | 19.10 | 19.20 |
| SI | SGM | 27.18 | 66.34 | 30.34 | 38.68 | 18.16 | 15.38 | 9.92 | 9.92 | 28.78 | 30.50 |
| SI | Ours(SGM) | 34.02 | 72.86 | 36.52 | 44.20 | 21.24 | 18.20 | 11.48 | 11.04 | 32.26 | 32.72 |
| SI | Ghost | 18.82 | 50.94 | 19.44 | 25.50 | 13.86 | 12.48 | 7.34 | 5.18 | 16.62 | 16.54 |
| SI | Ours(Ghost) | 24.78 | 59.38 | 25.20 | 31.26 | 17.12 | 14.04 | 8.04 | 6.06 | 19.34 | 18.78 |
| SI | MBA | 20.64 | 64.18 | 19.18 | 25.48 | 15.88 | 12.90 | 8.74 | 4.14 | 14.62 | 14.66 |
| SI | Ours(MBA) | 26.82 | 71.08 | 24.68 | 31.44 | 19.26 | 15.88 | 10.44 | 5.10 | 17.44 | 17.40 |
| TI | N/A | 14.36 | 38.32 | 15.94 | 19.82 | 10.98 | 10.48 | 6.40 | 5.34 | 11.22 | 11.86 |
| TI | Ours | 19.54 | 47.96 | 21.90 | 25.24 | 14.90 | 13.00 | 8.26 | 5.86 | 13.54 | 13.98 |
| TI | SGM | 21.96 | 57.62 | 26.92 | 33.92 | 15.68 | 14.04 | 8.94 | 9.66 | 22.62 | 24.24 |
| TI | Ours(SGM) | 28.24 | 64.48 | 32.56 | 39.46 | 19.00 | 16.76 | 10.62 | 10.26 | 25.32 | 25.96 |
| TI | Ghost | 15.66 | 43.02 | 17.02 | 22.74 | 12.56 | 10.96 | 6.86 | 4.96 | 12.68 | 12.54 |
| TI | Ours(Ghost) | 19.78 | 52.18 | 22.16 | 27.70 | 15.02 | 12.74 | 7.78 | 5.64 | 14.18 | 13.96 |
| TI | MBA | 18.48 | 60.86 | 19.36 | 24.06 | 15.62 | 13.28 | 8.68 | 4.82 | 12.56 | 12.84 |
| TI | Ours(MBA) | 24.92 | 67.28 | 26.94 | 30.46 | 19.84 | 16.66 | 11.24 | 5.68 | 15.76 | 15.00 |
| DI | N/A | 31.00 | 62.80 | 36.66 | 38.66 | 23.00 | 20.58 | 13.50 | 8.24 | 21.54 | 20.78 |
| DI | Ours | 38.54 | 70.12 | 41.84 | 45.06 | 26.88 | 22.82 | 14.80 | 9.06 | 24.84 | 23.30 |
| DI | SGM | 42.66 | 79.80 | 48.70 | 52.96 | 29.90 | 25.50 | 17.86 | 14.22 | 36.42 | 36.14 |
| DI | Ours(SGM) | 49.74 | 84.48 | 55.40 | 58.60 | 34.74 | 28.50 | 19.98 | 15.72 | 38.96 | 37.96 |
| DI | Ghost | 31.50 | 66.32 | 34.76 | 39.50 | 23.68 | 20.06 | 12.68 | 7.76 | 20.90 | 20.62 |
| DI | Ours(Ghost) | 37.18 | 71.74 | 40.36 | 44.68 | 25.36 | 21.44 | 13.60 | 7.90 | 22.96 | 22.74 |
| DI | MBA | 23.40 | 66.86 | 20.70 | 28.72 | 19.40 | 16.62 | 10.38 | 4.28 | 12.42 | 11.76 |
| DI | Ours(MBA) | 30.80 | 71.88 | 26.74 | 34.20 | 24.18 | 20.66 | 13.36 | 5.10 | 15.40 | 13.82 |

**图像分类**。表 1 给出用 BMAT 增强 9 种基础攻击的 ASR 结果，产生 24 个变体以评估其灵活性。如表所示，无论建立在 CNN 还是 Transformer 上，或集成的鲁棒模型上，用 BMAT 生成的对抗样本在 10 个受害模型上都表现出一致更强的泛化性，在 24 个组合上取得平均 23.28% 的 ASR 增益。

**与初始化及适配技术的比较**。基于动量的原生攻击使用零初始化，而 GMI 在固定代理上加入全局动量热启动。如表 2 所示，跨所有受害模型，BMAT 一致地产生高于原生与 GMI 变体的 ASR。我们也与代理适配攻击 DRA 和 FAUG 比较，BMAT 同样取得一致更好的迁移结果，证明双层极小极大协调的有效性。

**与双层及极小极大攻击的比较**。我们进一步与 RAP 和 BETAK 比较，它们在表述形式上更为相近。RAP 通过单层极小极大框架内的重复显式最大化提升迁移性；相比之下，BMAT 在统一的双层极小极大表述中建模初始化、扰动与代理适配之间的交互。如表 3 所示，在归一化计算预算（BP=40）下，BMAT 一致地取得高于 RAP 的 ASR，即使 RAP 把预算提高 10 倍仍更优。与依赖集成引导初始化更新的 BETAK 相比，BMAT 以显著更低的内存开销实现更强迁移性，表明无需集成依赖的统一协调的优势。

### 表 2：不同初始化类型与代理适配技术的分析

ImageNet、ResNet-50 backbone、ASR ↑。列 [1]–[10] 同表 1。

| 基础攻击 | 变体 | [1] | [2] | [3] | [4] | [5] | [6] | [7] | [8] | [9] | [10] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MI | N/A | 22.02 | 49.70 | 22.92 | 30.24 | 15.88 | 14.46 | 8.82 | 7.54 | 18.40 | 18.92 |
| MI | GMI | 25.70 | 57.84 | 26.02 | 35.92 | 17.16 | 15.56 | 9.76 | 7.84 | 21.02 | 21.86 |
| MI | Ours | 35.78 | 64.38 | 35.40 | 42.62 | 24.84 | 21.58 | 14.26 | 10.38 | 25.32 | 25.92 |
| VMI | N/A | 31.04 | 60.16 | 33.62 | 39.94 | 23.12 | 20.88 | 14.02 | 10.74 | 25.62 | 26.14 |
| VMI | GMI | 32.98 | 64.92 | 35.10 | 43.22 | 23.74 | 20.92 | 13.66 | 10.46 | 26.80 | 26.64 |
| VMI | Ours | 45.36 | 72.78 | 45.84 | 50.74 | 33.62 | 28.86 | 19.86 | 13.24 | 32.98 | 32.30 |
| PGD | DRA | 20.34 | 56.68 | 17.66 | 15.54 | 25.04 | 26.16 | 17.60 | 5.32 | 9.86 | 10.48 |
| PGD | Ours | 21.84 | 58.38 | 19.06 | 16.62 | 26.14 | 27.50 | 18.80 | 5.62 | 10.30 | 10.70 |
| PGD | FAUG | 21.70 | 32.34 | 22.96 | 21.02 | 15.42 | 14.20 | 10.60 | 8.24 | 18.38 | 19.62 |
| PGD | Ours | 25.48 | 37.34 | 27.52 | 25.06 | 19.60 | 17.74 | 12.42 | 9.06 | 21.12 | 22.02 |

### 表 3：归一化预算（反向传播次数 BP）下的比较

最佳结果以加粗标出。列为 CNN / CNN / Ensemble / Transformer 四类的代表值。

| 方法 | CNN | CNN | Ensemble | Transformer | Avg. ASR | 显存 (GB) | 运行时间 (s) |
|---|---|---|---|---|---|---|---|
| PGD (BP=10) | 10.93 | 5.73 | 7.16 | 8.24 | — | 3.21 | 2.68 |
| PGD (BP=40) | 11.05 | 5.25 | 6.70 | 8.00 | — | 3.22 | 3.15 |
| RAP (BP=40) | 7.31 | 4.67 | 3.71 | 5.44 | — | 3.75 | 3.07 |
| RAP (BP=400) | 13.74 | 6.46 | 7.47 | 9.68 | — | 5.46 | 6.91 |
| BETAK (BP=40) | 17.16 | 8.07 | 9.25 | 12.06 | — | 22.69 | 6.37 |
| Ours (BP=40) | 22.52 | 8.75 | 11.34 | 15.03 | — | 7.89 | 4.64 |

**译注**：原表的 Avg. ASR 列在 PDF 文本层没有给出逐格数值，这里留「—」。按 4 个分组列复算，Ours(BP=40) 为 14.41、BETAK 11.64、RAP(BP=400) 9.34、RAP(BP=40) 5.28、PGD(BP=40) 7.75。注意 BP 对齐只看反向传播次数，不覆盖 IGA 共轭梯度的迭代开销。

### 语义分割

表 4 给出基于 3 种代理结构的 mIoU 比较。基于动量的方法显著提升对抗样本迁移性。相比之下，EBAD 虽纳入来自额外代理模型的梯度，却难以产生泛化性更强的扰动。BMAT 则在多种模型上一致增强迁移性。值得注意的是，以 Segformer 为代理时，BMAT 的迁移性几乎是其他攻击者的 2 倍。

**关于迁移性的讨论**。分割结果进一步表明，更强的白盒优化不一定带来更强的黑盒迁移。当代理与受害模型共享相似 CNN 结构时，基于动量的攻击已经表现良好，但它们在 Transformer 受害模型上的增益不太稳定。BMAT 通过适配攻击轨迹（而非仅仅强化固定代理上的扰动更新）来改善这一更难的跨架构情形。

### 表 4：分割任务上与 6 种主流攻击的比较

Cityscapes、mIoU ↓。†、‡、∗ 表示生成对抗样本所用的白盒代理模型；最佳与次佳分别以加粗与下划线标出（译本不保留）。列：FCN† / UPerNet / PSANet / ISANet / DLV3-R50‡ / DLV3-R101 / PSP-R50 / PSP-R101 / Segformer∗ / Setr。

代理 = FCN†：

| 攻击者 | FCN† | UPerNet | PSANet | ISANet | DLV3-R50 | DLV3-R101 | PSP-R50 | PSP-R101 | Segformer | Setr |
|---|---|---|---|---|---|---|---|---|---|---|
| Clean Data | 72.25 | 77.10 | 77.63 | 78.49 | 79.09 | 80.20 | 77.85 | 78.34 | 76.54 | 78.10 |
| PGD | 1.97† | 3.74 | 3.43 | 3.31 | 3.52 | 8.09 | 3.61 | 6.83 | 33.96 | 42.09 |
| SegPGD | 2.02† | 3.60 | 3.33 | 3.05 | 3.09 | 10.04 | 3.20 | 7.98 | 36.65 | 44.73 |
| CosPGD | 2.63† | 5.74 | 5.10 | 4.50 | 4.96 | 13.42 | 5.37 | 10.40 | 35.30 | 42.79 |
| NI | 1.89† | 3.92 | 3.76 | 2.77 | 3.58 | 7.23 | 3.28 | 5.79 | 29.40 | 40.43 |
| MI | 2.40† | 3.57 | 3.38 | 3.17 | 3.55 | 6.52 | 3.51 | 5.39 | 27.81 | 38.75 |
| EBAD | 2.00† | 3.83 | 3.55 | 3.34 | 3.54 | 8.40 | 3.81 | 7.05 | 33.91 | 42.10 |
| Ours | 1.75† | 2.74 | 2.60 | 2.42 | 2.81 | 5.30 | 2.62 | 4.44 | 26.58 | 38.35 |

代理 = DLV3-R50‡：

| 攻击者 | FCN | UPerNet | PSANet | ISANet | DLV3-R50‡ | DLV3-R101 | PSP-R50 | PSP-R101 | Segformer | Setr |
|---|---|---|---|---|---|---|---|---|---|---|
| PGD | 7.55 | 4.85 | 2.74 | 4.78 | 0.81‡ | 15.02 | 3.04 | 11.43 | 41.04 | 48.37 |
| SegPGD | 10.43 | 6.20 | 3.74 | 4.43 | 1.08‡ | 18.02 | 4.40 | 14.45 | 43.57 | 49.74 |
| CosPGD | 10.57 | 6.34 | 3.94 | 5.23 | 0.64‡ | 20.31 | 4.99 | 14.75 | 41.78 | 48.73 |
| NI | 5.88 | 4.80 | 5.41 | 4.34 | 2.11‡ | 9.88 | 4.14 | 6.77 | 33.82 | 45.19 |
| MI | 5.57 | 4.29 | 2.95 | 4.05 | 0.99‡ | 9.55 | 3.77 | 6.52 | 32.99 | 43.38 |
| EBAD | 7.42 | 4.90 | 2.62 | 4.83 | 0.77‡ | 15.45 | 3.20 | 11.50 | 41.16 | 48.45 |
| Ours | 2.60 | 1.96 | 2.16 | 2.31 | 1.34‡ | 4.54 | 1.86 | 3.57 | 28.53 | 42.61 |

代理 = Segformer∗：

| 攻击者 | FCN | UPerNet | PSANet | ISANet | DLV3-R50 | DLV3-R101 | PSP-R50 | PSP-R101 | Segformer∗ | Setr |
|---|---|---|---|---|---|---|---|---|---|---|
| PGD | 31.43 | 32.61 | 33.51 | 27.22 | 30.49 | 35.22 | 32.47 | 33.56 | 1.85∗ | 43.16 |
| SegPGD | 31.85 | 32.98 | 34.47 | 27.79 | 31.11 | 36.09 | 32.86 | 34.05 | 3.20∗ | 44.05 |
| CosPGD | 30.94 | 32.26 | 33.25 | 26.39 | 29.79 | 34.30 | 32.11 | 32.84 | 1.70∗ | 43.47 |
| NI | 23.68 | 24.44 | 27.23 | 15.67 | 20.90 | 26.59 | 24.01 | 23.12 | 2.84∗ | 40.43 |
| MI | 24.09 | 24.37 | 26.93 | 16.23 | 21.28 | 26.21 | 24.60 | 23.03 | 2.09∗ | 38.95 |
| EBAD | 31.12 | 32.59 | 33.63 | 27.16 | 30.21 | 35.19 | 32.70 | 33.27 | 1.89∗ | 43.27 |
| Ours | 10.48 | 13.08 | 14.36 | 8.63 | 10.25 | 14.10 | 12.78 | 11.11 | 2.70∗ | 37.52 |

**定性比较**。图 3 给出 4 个受害模型上的攻击结果可视化。如图所示，所有攻击方法都降低视觉质量，而 BMAT 产生最严重的退化，使基于 CNN 的受害模型几乎失效。对 Transformer 受害模型，BMAT 损害关键物体与区域的分割。

![图 3：Cityscapes 上的攻击结果可视化](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-01.png)

**图 3**：4 个受害模型上的攻击结果可视化，包括 (a) DLV3-R101、(b) PSP-R101、(c) Segformer、(d) Setr。图注称采用 Segformer 作为代理模型。

**译注**：紧邻图 3 的正文 Qualitative Comparison 写「we present the attack results ... using DLV3-R50 as the surrogate model」，与图注的「Segformer as the surrogate model」矛盾。译本保留两处原文说法，引用该图前须定版本。

## 4.2 机制分析

**三元耦合动态**。我们在图 4 中可视化 IP（δ）、扰动（ϕ）与代理适配（ω）的交互。左：SWM 在约 10 步内重塑代理损失地形，产生约 5% 的损失下降与比固定预训练代理更平滑的优化区域。右：学到的 IP 从噪声（δ₁）演化为结构化模式（δ₃），把轨迹引向更高的特征偏移，用 1 − cos(f_clean, f_adv) 量化，其中 f(·) 表示分类头之前的归一化深度特征。以 ϕ₀ = δ₃ 初始化的诱导扰动比 PGD 产生更大的偏移，带来 40.24% 的相对增益，表明迁移性源于变量的协同演化，而非孤立的扰动更新。

**IGA 与 SWM 模块**。如表 5 所示，IGA 主要增强架构内迁移，一致地改善 CNN 受害模型上的 ASR。加入 SWM 则为 Transformer 受害模型带来互补增益，证实代理适配对跨架构迁移尤其有用。

### 表 5：以 MI 为基础攻击的 IGA 与 SWM 消融

Cityscapes、mIoU ↓。列同表 4。

代理 = FCN†：

| 攻击者 | FCN† | UPerNet | PSANet | ISANet | DLV3-R50 | DLV3-R101 | PSP-R50 | PSP-R101 | Segformer | Setr |
|---|---|---|---|---|---|---|---|---|---|---|
| MI | 2.40† | 3.57 | 3.38 | 3.17 | 3.55 | 6.52 | 3.51 | 5.39 | 27.81 | 38.75 |
| MI+IGA | 1.56† | 2.40 | 2.20 | 1.98 | 2.39 | 4.64 | 2.32 | 4.29 | 27.16 | 40.07 |
| MI+IGA+SWM | 1.75† | 2.74 | 2.60 | 2.42 | 2.81 | 5.30 | 2.62 | 4.44 | 26.58 | 38.35 |

代理 = DLV3-R50‡：

| 攻击者 | FCN | UPerNet | PSANet | ISANet | DLV3-R50‡ | DLV3-R101 | PSP-R50 | PSP-R101 | Segformer | Setr |
|---|---|---|---|---|---|---|---|---|---|---|
| MI | 5.57 | 4.29 | 2.95 | 4.05 | 0.99‡ | 9.55 | 3.77 | 6.52 | 32.99 | 43.38 |
| MI+IGA | 1.92 | 1.56 | 1.79 | 1.70 | 1.20‡ | 3.96 | 1.48 | 3.11 | 29.78 | 44.42 |
| MI+IGA+SWM | 2.60 | 1.96 | 2.16 | 2.31 | 1.34‡ | 4.54 | 1.86 | 3.57 | 28.53 | 42.61 |

**译注**：按表 5 逐格核对，加入 SWM 后 8 个 CNN 受害模型的 mIoU 在两组代理下**全部升高（即迁移变差）**：FCN 代理为 +0.15~+0.66，DLV3-R50 代理为 +0.14~+0.68；只有 2 个 Transformer 受害模型改善（−0.58~−1.81）。正文只写「SWM 为 Transformer 受害模型带来互补增益」，未提 CNN 侧的退化。这是本方法收益结构的真实边界，详见速览。

![图 4：三元耦合协调过程可视化](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-12-image-01.png)

**图 4**：BMAT 三元耦合协调过程可视化。左：SWM 在约 10 步内展平代理损失地形。右：δ 把轨迹引向更好的特征偏移区域。

**伪代理模型**。主实验使用辅助代理设定，其中 P 由 Inc-v3 实例化。为测试 BMAT 在无需额外受害模型访问或架构先验时的有效性，我们也用白盒代理的贝叶斯版本（通过权重采样 [37]）实例化 P。在这一单代理零先验设定下，BMAT 相对基线仍把平均 ASR 提升 30.17% 与 58.34%（表 6），表明增益主要来自其内部协调。使用更强的 CNN 或 Transformer 伪代理进一步把迁移性偏向相应的受害模型族（表 7）。这一区分澄清了辅助伪代理并非 BMAT 所必需，它只提供可选的代理多样性来源，而单代理设定已验证双层级轨迹效应。

### 表 6：单代理零先验设定下的 BMAT 消融

图像分类，无额外受害模型监督，ASR ↑。列 [1]–[10] 同表 1。

| 攻击者 | [1] | [2] | [3] | [4] | [5] | [6] | [7] | [8] | [9] | [10] |
|---|---|---|---|---|---|---|---|---|---|---|
| PGD | 13.64 | 36.58 | 13.28 | 16.84 | 10.34 | 9.38 | 5.58 | 4.22 | 11.04 | 12.80 |
| Ours（单代理） | 17.10 | 63.16 | 17.04 | 25.98 | 13.30 | 11.54 | 6.48 | 4.28 | 14.28 | 15.68 |
| PGD+MBA | 15.34 | 57.22 | 14.04 | 20.40 | 11.10 | 10.26 | 6.26 | 3.78 | 12.22 | 13.28 |
| Ours（单代理） | 26.08 | 76.20 | 25.56 | 36.54 | 19.30 | 15.46 | 9.58 | 5.02 | 19.98 | 19.28 |

### 表 7：不同伪代理结构的消融

Cityscapes、mIoU ↓。†、‡、∗ 表示相应的伪代理。代理为 DLV3-R50；列：FCN† / UPerNet / PSANet / ISANet / DLV3-R101 / PSP-R50‡ / PSP-R101 / Segformer∗ / Setr（此表 9 列，无 DLV3-R50 列，因为它是代理）。

| 伪代理 | FCN† | UPerNet | PSANet | ISANet | DLV3-R101 | PSP-R50‡ | PSP-R101 | Segformer∗ | Setr |
|---|---|---|---|---|---|---|---|---|---|
| FCN† | 2.74† | 2.11 | 2.49 | 2.60 | 4.42 | 1.97 | 3.49 | 29.92 | 45.50 |
| PSP-R50‡ | 2.67 | 1.76 | 2.33 | 2.19 | 2.85 | 1.77‡ | 2.68 | 31.01 | 45.37 |
| Segformer∗ | 3.51 | 2.85 | 2.55 | 2.50‡ | 4.76 | 2.21 | 4.09 | 12.32∗ | 41.86 |

**攻击迭代次数的公平性分析**。表 8 给出对攻击迭代次数的详细消融。PGD 在 K=10 附近几乎饱和，把 K 增加到 20 或 40 只带来边际甚至下降的增益。相比之下，BMAT 以 (T, K̃, K) = (2,5,10) 和 (3,10,10) 的配置，即使 PGD 被允许使用更多迭代，仍一致优于 PGD；例如在 K=20 和 K=40 时，BMAT 平均分别比 PGD 提升 +25.87% 和 +41.45%。这些结果表明，迁移性不是靠更强的代理过优化就能改善的。相反，BMAT 通过把任务特定的扰动 ϕ 与任务无关的种子 δ 分离，改善轨迹层面的泛化。

### 表 8：攻击迭代次数消融

图像分类、ASR ↑。列 [1]–[10] 同表 1。

| 攻击者 | [1] | [2] | [3] | [4] | [5] | [6] | [7] | [8] | [9] | [10] |
|---|---|---|---|---|---|---|---|---|---|---|
| PGD, K=10 | 13.64 | 36.58 | 13.28 | 16.84 | 10.34 | 9.38 | 5.58 | 4.22 | 11.04 | 12.80 |
| PGD, K=20 | 13.92 | 38.72 | 13.48 | 19.50 | 10.10 | 9.54 | 5.46 | 4.48 | 12.56 | 13.70 |
| Ours, (2,5,10) | 18.62 | 43.40 | 18.38 | 22.04 | 13.70 | 13.02 | 7.78 | 5.82 | 13.66 | 15.10 |
| PGD, K=40 | 13.22 | 38.40 | 13.56 | 19.10 | 9.32 | 8.68 | 4.90 | 4.28 | 12.18 | 13.68 |
| Ours, (3,10,10) | 20.26 | 47.86 | 20.46 | 24.72 | 14.58 | 13.32 | 8.02 | 6.04 | 15.18 | 16.00 |

**快速与完整 BMAT**。为澄清主结果背后的默认实现选择，我们在表 9 中比较 fast 变体与 full 变体。在 fast 变体中，Phase-I 通过基于 SWM 的扰动—代理适配学习轨迹种子，Phase-II 使用标准 sign/projection 更新以实现高效部署。这也说明 Phase-I 不是普通的预热：SWM 内层响应直接塑造基于 IGA 的 IP 更新，因此学到的种子在进入快速 Phase-II 攻击前已编码扰动—代理的联合适配。full 变体在 Phase-II 保留 SWM，带来更高的平均 ASR，尤其在集成与 Transformer 受害模型上，但在 batch size 1 下有额外的时间与内存开销。这些结果表明 fast 变体提供实用的精度—效率权衡，而 full 变体进一步验证在整个攻击轨迹中保持联合适配的收益。

### 表 9：Fast/Full BMAT 与强组合基线的比较（ImageNet）

batch size 1 下测量运行时间与峰值显存。「单代理」用同一 ResNet-50 代理的贝叶斯版本作 P；「辅助代理」用 Inc-v3 作 P；「Full」在 Phase-II 保留 SWM。ASR ↑。列：CNN / CNN / Ensemble / Transformer 四类代表值、Avg. ASR、运行时间、峰值显存。

| 方法 | CNN | CNN | Ensemble | Transformer | Avg. ASR | 运行时间 | 峰值显存 |
|---|---|---|---|---|---|---|---|
| DI-MI | 55.95 | 29.57 | 27.60 | 39.53 | — | 0.347s | 399MB |
| BMAT (Fast, 单代理) | 66.75 | 37.97 | 28.13 | 46.53 | — | 1.489s | 1201MB |
| BMAT (Full, 单代理) | 68.63 | 42.00 | 30.67 | 49.25 | — | 1.616s | 1290MB |
| BMAT (辅助代理) | 65.73 | 44.50 | 32.43 | 49.37 | — | 1.556s | 1157MB |
| DI-MI-MBA | 61.48 | 37.73 | 26.50 | 43.86 | — | 0.348s | 992MB |
| BMAT (Fast, 单代理) | 65.23 | 42.13 | 26.77 | 46.76 | — | 1.509s | 1203MB |
| BMAT (Full, 单代理) | 67.05 | 44.50 | 28.57 | 48.74 | — | 1.598s | 1295MB |
| BMAT (辅助代理) | 65.23 | 46.40 | 27.83 | 48.36 | — | 1.583s | 1153MB |

**译注**：Fast 变体运行时间约为 DI-MI 的 4.3 倍、峰值显存约 3 倍。Avg. ASR 列在 PDF 文本层无逐格数值，留「—」。

## 4.3 消融研究

**超参数**。如图 5 所示，使用更大的 T 带来更好的迁移性，尤其在从 1 到 3 时，但更大的 T 也意味着更高运行成本。使用更大的 K̃ 只带来边际性能增益。至于 τ，在 τ=0.1 或 0.5 时观察到相对更好的性能。

**译注**：图 5 的曲线数值不在 PDF 文本层，只能作趋势描述，精确数须回原页查看。τ 的消融取值（0.1、0.5）可引用，因为正文明确写出。

<!-- 归档图片索引 -->

<details>
<summary>本章归档图片（37 张，含提取碎片；原图按 PDF 顺序编号）</summary>

![page-11-image-01.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-01.png)
![page-11-image-02.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-02.png)
![page-11-image-03.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-03.png)
![page-11-image-04.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-04.png)
![page-11-image-05.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-05.png)
![page-11-image-06.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-06.png)
![page-11-image-07.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-07.png)
![page-11-image-08.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-08.png)
![page-11-image-09.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-09.png)
![page-11-image-10.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-10.png)
![page-11-image-11.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-11.png)
![page-11-image-12.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-12.png)
![page-11-image-13.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-13.png)
![page-11-image-14.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-14.png)
![page-11-image-15.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-15.png)
![page-11-image-16.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-16.png)
![page-11-image-17.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-17.png)
![page-11-image-18.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-18.png)
![page-11-image-19.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-19.png)
![page-11-image-20.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-20.png)
![page-11-image-21.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-21.png)
![page-11-image-22.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-22.png)
![page-11-image-23.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-23.png)
![page-11-image-24.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-24.png)
![page-11-image-25.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-25.png)
![page-11-image-26.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-26.png)
![page-11-image-27.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-27.png)
![page-11-image-28.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-28.png)
![page-11-image-29.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-29.png)
![page-11-image-30.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-11-image-30.png)
![page-12-image-01.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-12-image-01.png)
![page-12-image-03.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-12-image-03.png)
![page-12-image-04.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-12-image-04.png)
![page-12-image-05.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-12-image-05.png)
![page-12-image-06.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-12-image-06.png)
![page-12-image-09.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-12-image-09.png)
![page-12-image-12.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-12-image-12.png)

</details>
