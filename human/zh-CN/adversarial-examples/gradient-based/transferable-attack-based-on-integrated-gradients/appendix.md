# 附录

[中文目录](index.md) · [原始 PDF 第 14 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=14)

## A.1 式（10）的证明

对 ReLU 网络⁵ 可以证明，$\nabla(\mathrm{IG}_i(x))$ 的第 $j$ 个元素为：

$$
\frac{\partial \mathrm{IG}_i(x)}{\partial x_j} =
\begin{cases}
\dfrac{\partial \mathrm{IG}_i(x)}{\partial x_j}, & \text{若 } i = j,\\
0, & \text{否则}.
\end{cases}
$$

考虑 $\dfrac{\partial \mathrm{IG}_i(x)}{\partial x_j} = \dfrac{\partial}{\partial x_j}\Big\{(x_i - r_i) \times \int_{\eta=0}^{1} \frac{\partial f(r + \eta \times (x - r))}{\partial x_i}\, d\eta\Big\}$。使用乘积法则，我们有

$$
\frac{\partial (x_i - r_i)}{\partial x_j} \times \int_{\eta=0}^{1} \frac{\partial f(r + \eta \times (x - r))}{\partial x_i}\, d\eta
+ (x_i - r_i) \times \int_{\eta=0}^{1} \frac{\partial}{\partial x_j} \frac{\partial f(r + \eta \times (x - r))}{\partial x_i}\, d\eta.
$$

$\dfrac{\partial (x_i - r_i)}{\partial x_j} = 0$（若 $i \ne j$），否则 $= 1$。于是第一项变为

$$
\frac{\partial (x_i - r_i)}{\partial x_j} \times \int_{\eta=0}^{1} \frac{\partial f(r + \eta \times (x - r))}{\partial x_i}\, d\eta =
\begin{cases}
\int_{\eta=0}^{1} \frac{\partial f(r + \eta \times (x - r))}{\partial x_i}\, d\eta, & \text{若 } i = j,\\
0, & \text{否则}.
\end{cases}
$$

第二项中的 $\int_{\eta=0}^{1} \frac{\partial}{\partial x_j} \frac{\partial f(r + \eta \times (x - r))}{\partial x_i}\, d\eta$ 因网络中的 ReLU 函数而为零。因此，

$$
\frac{\partial \mathrm{IG}_i(x)}{\partial x_j} =
\begin{cases}
\int_{\eta=0}^{1} \frac{\partial f(r + \eta \times (x - r))}{\partial x_i}\, d\eta, & \text{若 } i = j,\\
0, & \text{否则}.
\end{cases} \tag{14}
$$

由于 $\frac{\partial \mathrm{IG}_i(x)}{\partial x_i} = \int_{\eta=0}^{1} \frac{\partial f(r + \eta \times (x - r))}{\partial x_i}\, d\eta$，式（14）可写为

$$
\frac{\partial \mathrm{IG}_i(x)}{\partial x_j} =
\begin{cases}
\dfrac{\partial \mathrm{IG}_i(x)}{\partial x_j}, & \text{若 } i = j,\\
0, & \text{否则}.
\end{cases} \tag{15}
$$

> 译注⁵：原文脚注为「术语 ReLU 网络指那些因计算单元 ReLU($w^T v$) 而二阶导数为零的网络，其中 $w$ 为网络参数，$v$ 为来自上一层的输入。」

## A.2 为什么使用后向差分

有人可能会问，为什么式（12）中使用后向差分，而非前向差分，即 $(\mathrm{IG}_i(x + h\Delta x) - \mathrm{IG}_i(x))/h$。若使用前向差分，且把前向差分中的目标积分梯度（即 $\mathrm{IG}_i(x + h\Delta x)$）设为零，则

$$
\frac{\partial \mathrm{IG}_i(x)}{\partial x_i} \approx -\frac{\mathrm{IG}_i(x)}{h} \tag{16}
$$

其中 $h > 0$。攻击方程将变为

$$
\tilde{x} = x + \alpha \times \mathrm{sign}(\mathrm{IG}(f_y, x)). \tag{17}
$$

考虑 IG 的离散向量形式

$$
\mathrm{IG}(f, x, r) = (x - r) \circ \frac{1}{m}\sum_{i=0}^{m} \nabla f\Big(r + \frac{i}{m} \times (x - r)\Big), \tag{18}
$$

其中 $\circ$ 为哈达玛积（即逐元素乘积）。注意到，当 $i/m$（即式（1）中 $\eta$ 的离散形式）接近 1 时，$\nabla f(r + \frac{i}{m}\times(x - r))$ 可近似 $\nabla f(x)$。如果我们只用 $i/m$ 接近 1 的 $\nabla f(r + \frac{i}{m}\times(x - r))$ 来计算式（17），式（17）就是梯度上升的一个近似。相反，如果我们只用 $i/m$ 接近 1 的 $\nabla f(r + \frac{i}{m}\times(x - r))$ 来计算所提出攻击方程（即式 3）中的积分梯度，式（3）实际上是梯度下降的一个近似。由于我们希望最小化 $f$，我们在式（12）上应用后向差分，式（3）中的 TAIG-S 执行的是梯度下降的近似。

## A.3 与当前最先进方法的比较

### A.3.1 主比较的更多结果

本节提供正文省略的关于 LinBP、SI 与 AOA 比较的更多实验结果。表 6 给出 TAIG-S 与 TAIG-R 在 $\varepsilon = 4/255,\ 8/255,\ 16/255$ 下运行 20、50、100 次迭代的非定向攻击结果。表 5 汇总了不同方法以 FGSM 为后端做单步攻击的结果。表 7 列出不同方法在定向攻击设定下的实验结果。这些结果凸显了所提方法的有效性，尤其是 TAIG-R。

我们还在不同 $\varepsilon$、与 TAIG-S 和 TAIG-R 相同梯度计算次数下，对 LinBP、SI、TAIG-S 与 TAIG-R 做了比较，结果列于表 8。对 AOA，SGLPR 的计算太慢，我们发现在 $\varepsilon = 16/255$ 下，AOA 的平均攻击成功率只从 32.07（100 次迭代）变到 32.19（300 次迭代）。由于 AOA 的结果不如 LinBP 与 SI，我们没有让它跑更多迭代。表 8 表明，更多梯度计算次数会略微提升 SI 与 LinBP 的性能，但它们仍不如 TAIG-R。

### A.3.2 在 VGG19 上与 LinBP 的比较

第 4.2 节表明 LinBP 在所有方法中表现第二好。因此，我们以 VGG19 为代理模型、在 $\varepsilon = 16/255$ 下比较 TAIG-R 与 LinBP。LinBP 对从何处开始修改网络的位置选择很敏感。为找到开始修改的最佳位置，我们分别测试 VGG19 中所有可能的位置，用 100 次迭代从这 16 个不同位置生成对抗样本，再用六个黑盒模型比较其表现。表 9 给出实验结果。我们选取 SENet 与 ResNet 作为两个例子，在图 4 中展示 LinBP 的攻击成功率如何随 VGG19 中位置的选择而变化。基于表 9，我们选出表现最好的两个修改位置，用它们以 3000 次梯度计算生成对抗样本，结果列于表 10。

![page-17-image-01.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-17-image-01.png)

**图 4.** LinBP 攻击成功率随 VGG19 中位置选择变化的示意。

### A.3.3 与 VT 和 Admix 的比较

本节把 TAIG-R 与使用其他后端方法的 Admix（Wang et al., 2021）和 VT（Wang & He, 2021）作比较。Admix 用 MIFGSM 作为基本迭代方法（MI-Admix），VT 有两个版本 NI-VT 与 MI-VT，分别用 MIFGSM 与 NIFGSM 作为后端方法。VT 与 Admix 都在其研究中使用 InceptionV3 作为代理模型，并提供了所用的 1000 张图像。其实验中 $\varepsilon$ 设为 16/255。因此，我们在 InceptionV3 上、在相同的 1000 张图像与相同 $\varepsilon$ 下运行 TAIG-R。所有方法都用 3000 次梯度计算。表 11 列出这些方法在不同模型上的攻击成功率，表明 TAIG-R 在所有模型上都优于 MI-Admix、MI-VT 与 NI-VT。NI-VT 略优于 MI-VT。由于 NI-VT 表现最好，我们进一步以 ResNet50 为代理模型、在不同 $\varepsilon$ 下用评估所用的 5000 张图像运行 NI-VT，结果列于表 12。

## A.4 与其他方法的组合

第 4.3 节在 $\varepsilon = 0.03,\ 0.05,\ 0.1$ 下研究了 LinBP、DI 与 ILA 使用不同后端攻击的情形。本节给出同一设置在 $\varepsilon = 4/255,\ 8/255,\ 16/255$ 下的实验结果，列于表 13，表明 TAIG-R 与 TAIG-S 提升了其他方法的迁移性。此外，同样的组合也在定向设定下作了检验，结果列于表 14，表明 TAIG-S 与 TAIG-R 在定向攻击中也提升了不同方法的迁移性。不过，TAIG-S 与 TAIG-R 同其他方法的组合并不总能提升 TAIG-S 与 TAIG-R 自身的性能，这与非定向攻击中的观察不同。通过比较表 7 与表 14 可以注意到，在定向设定下，TAIG-R 的迁移性在与其它方法组合时反而可能受损，TAIG-S 与 ILA 组合时性能也会下降。

**表 5.** 非定向设定下不同方法以 FGSM 做单步攻击的攻击成功率（%）。符号 ∗ 表示生成对抗样本的代理模型。

| 方法 | ε | ResNet∗ | Inception | PNASNet | SENet | DenseNet | MobilenNet | Average |
|---|---|---|---|---|---|---|---|---|
| AOA | 0.03 | 90.62 | 25.78 | 9.60 | 11.10 | 28.92 | 28.10 | 20.70 |
| | 0.05 | 88.72 | 38.44 | 16.20 | 20.70 | 39.90 | 40.20 | 31.09 |
| | 0.1 | 88.94 | 62.40 | 33.00 | 44.00 | 60.34 | 72.10 | 54.37 |
| SI | 0.03 | 61.26 | 20.00 | 10.18 | 10.54 | 20.10 | 32.86 | 18.74 |
| | 0.05 | 77.68 | 37.26 | 23.28 | 24.78 | 49.48 | 54.80 | 37.92 |
| | 0.1 | 91.90 | 66.10 | 53.50 | 56.82 | 78.66 | 83.96 | 67.81 |
| LinBP | 0.03 | 74.46 | 16.06 | 8.02 | 12.08 | 29.82 | 34.12 | 20.02 |
| | 0.05 | 75.58 | 25.46 | 25.62 | 22.56 | 42.66 | 50.42 | 33.34 |
| | 0.1 | 84.84 | 45.12 | 33.00 | 45.50 | 64.46 | 81.44 | 53.90 |
| TAIG-S | 0.03 | 84.00 | 25.32 | 14.96 | 17.48 | 38.80 | 39.30 | 27.17 |
| | 0.05 | 87.16 | 38.56 | 27.24 | 31.16 | 53.70 | 56.30 | 41.39 |
| | 0.1 | 91.52 | 61.32 | 51.30 | 57.02 | 76.46 | 83.28 | 65.88 |
| TAIG-R | 0.03 | 92.92 | 34.32 | 24.14 | 24.10 | 49.12 | 48.48 | 36.03 |
| | 0.05 | 96.48 | 53.64 | 44.02 | 46.36 | 68.06 | 66.86 | 55.79 |
| | 0.1 | 98.94 | 79.16 | 75.98 | 76.48 | 89.22 | 90.24 | 82.22 |

**表 6.** 非定向设定下不同方法的攻击成功率（%）。符号 ∗ 表示生成对抗样本的代理模型。

| 方法 | ε | ResNet∗ | Inception | PNASNet | SENet | DenseNet | MobileNet | Average |
|---|---|---|---|---|---|---|---|---|
| AOA | 4/255 | 99.80 | 10.64 | 1.50 | 2.64 | 11.18 | 12.34 | 7.66 |
| | 8/255 | 99.86 | 20.50 | 4.44 | 6.98 | 22.36 | 24.16 | 15.69 |
| | 16/255 | 99.78 | 40.70 | 11.50 | 18.92 | 40.78 | 48.44 | 32.07 |
| SI | 4/255 | 99.64 | 8.84 | 3.88 | 5.42 | 19.10 | 20.50 | 11.55 |
| | 8/255 | 100.00 | 20.82 | 11.76 | 15.90 | 41.12 | 42.74 | 26.47 |
| | 16/255 | 100.00 | 44.82 | 32.06 | 42.06 | 71.72 | 69.82 | 52.10 |
| LinBP | 4/255 | 99.98 | 8.78 | 6.60 | 12.20 | 25.04 | 27.32 | 15.99 |
| | 8/255 | 100.00 | 29.98 | 27.26 | 43.40 | 64.88 | 64.68 | 46.04 |
| | 16/255 | 100.00 | 74.30 | 73.98 | 88.50 | 94.78 | 94.00 | 85.11 |
| TAIG-S | 4/255 | 99.98 | 10.10 | 4.54 | 6.60 | 21.62 | 25.02 | 13.58 |
| | 8/255 | 100.00 | 26.14 | 15.02 | 22.64 | 49.80 | 52.74 | 33.27 |
| | 16/255 | 100.00 | 55.34 | 43.04 | 57.86 | 82.08 | 80.66 | 63.80 |
| TAIG-R | 4/255 | 99.96 | 17.04 | 8.66 | 11.60 | 35.38 | 37.28 | 21.99 |
| | 8/255 | 100.00 | 45.44 | 34.00 | 41.62 | 73.72 | 73.86 | 53.73 |
| | 16/255 | 100.00 | 84.30 | 78.82 | 84.72 | 97.00 | 95.90 | 88.15 |

**表 7.** 定向设定下不同方法以 IFGSM 的攻击成功率（%）。符号 ∗ 表示生成对抗样本的代理模型。

| 方法 | ε | ResNet∗ | Inception | PNASNet | SENet | DenseNet | MobilenNet | Average |
|---|---|---|---|---|---|---|---|---|
| SI | 0.03 | 99.36 | 0.00 | 0.00 | 0.00 | 0.04 | 0.08 | 0.02 |
| | 0.05 | 99.98 | 0.14 | 0.12 | 0.14 | 0.70 | 0.28 | 0.28 |
| | 0.10 | 100.00 | 0.48 | 0.00 | 0.98 | 2.60 | 1.02 | 1.02 |
| LinBP | 0.03 | 99.00 | 0.08 | 0.34 | 0.78 | 1.56 | 0.76 | 0.70 |
| | 0.05 | 99.58 | 0.94 | 2.00 | 3.58 | 6.90 | 3.56 | 3.40 |
| | 0.10 | 99.48 | 5.58 | 8.22 | 9.18 | 18.58 | 8.96 | 10.10 |
| TAIG-S | 0.03 | 98.06 | 0.02 | 0.04 | 0.12 | 0.76 | 0.34 | 0.26 |
| | 0.05 | 98.28 | 0.42 | 0.66 | 0.98 | 3.46 | 1.76 | 1.46 |
| | 0.10 | 98.36 | 1.86 | 3.52 | 4.74 | 11.30 | 4.34 | 5.15 |
| TAIG-R | 0.03 | 98.06 | 0.62 | 1.18 | 1.16 | 4.52 | 2.58 | 2.01 |
| | 0.05 | 98.32 | 4.66 | 7.26 | 7.08 | 18.54 | 9.60 | 9.43 |
| | 0.10 | 98.04 | 17.00 | 31.12 | 20.48 | 40.98 | 20.56 | 26.03 |

**表 8.** 非定向设定下、以 IFGSM 且与 TAIG-S 和 TAIG-R 相同梯度计算次数时不同方法的攻击成功率（%）。符号 ∗ 表示生成对抗样本的代理模型。

| 方法 | ε | 梯度计算次数 | ResNet∗ | Inception | Pnasnet | Senet | Densenet | Mobilenet | Average |
|---|---|---|---|---|---|---|---|---|---|
| SI | 4/255 | 600 | 99.90 | 8.12 | 3.58 | 4.90 | 17.34 | 19.42 | 10.67 |
| | 8/255 | 1500 | 100.00 | 20.40 | 11.12 | 16.12 | 40.04 | 42.54 | 26.04 |
| | 16/255 | 3000 | 100.00 | 48.48 | 35.68 | 48.96 | 73.92 | 72.84 | 55.98 |
| | 0.03 | 600 | 100.00 | 22.28 | 12.06 | 17.80 | 42.28 | 44.38 | 27.76 |
| | 0.05 | 1500 | 100.00 | 39.40 | 26.68 | 37.48 | 64.78 | 65.10 | 46.69 |
| | 0.1 | 3000 | 100.00 | 68.68 | 61.26 | 72.56 | 88.66 | 87.56 | 75.74 |
| LinBP | 4/255 | 600 | 99.98 | 8.70 | 6.30 | 11.70 | 24.72 | 26.62 | 15.61 |
| | 8/255 | 1500 | 100.00 | 29.52 | 27.10 | 43.16 | 64.12 | 63.22 | 45.42 |
| | 16/255 | 3000 | 100.00 | 74.02 | 74.50 | 87.48 | 94.86 | 94.68 | 85.11 |
| | 0.03 | 600 | 100.00 | 30.48 | 27.98 | 43.78 | 65.50 | 64.52 | 46.45 |
| | 0.05 | 1500 | 100.00 | 61.80 | 59.40 | 77.80 | 89.28 | 88.78 | 75.41 |
| | 0.1 | 3000 | 100.00 | 93.62 | 94.22 | 98.02 | 99.24 | 98.88 | 96.80 |
| TAIG-S | 4/255 | 600 | 99.98 | 10.10 | 4.54 | 6.60 | 21.62 | 25.02 | 13.58 |
| | 8/255 | 1500 | 100.00 | 26.14 | 15.02 | 22.64 | 49.80 | 52.74 | 33.27 |
| | 16/255 | 3000 | 100.00 | 55.34 | 43.04 | 57.86 | 82.08 | 80.66 | 63.80 |
| | 0.03 | 600 | 100.00 | 24.98 | 14.06 | 20.32 | 48.66 | 50.56 | 31.72 |
| | 0.05 | 1500 | 100.00 | 43.56 | 30.68 | 42.74 | 71.92 | 71.76 | 52.13 |
| | 0.1 | 3000 | 100.00 | 69.68 | 60.06 | 74.78 | 91.54 | 89.70 | 77.15 |
| TAIG-R | 4/255 | 600 | 99.96 | 17.04 | 8.66 | 11.60 | 35.38 | 37.28 | 21.99 |
| | 8/255 | 1500 | 100.00 | 45.44 | 34.00 | 41.62 | 73.72 | 73.86 | 53.73 |
| | 16/255 | 3000 | 100.00 | 84.30 | 78.82 | 84.72 | 97.00 | 95.90 | 88.15 |
| | 0.03 | 600 | 100.00 | 46.06 | 33.82 | 40.14 | 72.52 | 71.58 | 52.82 |
| | 0.05 | 1500 | 100.00 | 74.22 | 66.30 | 73.46 | 93.62 | 91.56 | 79.83 |
| | 0.1 | 3000 | 100.00 | 95.18 | 94.50 | 96.02 | 99.60 | 99.20 | 96.90 |

## A.5 基于检测的高级防御模型上的评估

本节评估 TAIG-S 与 TAIG-R 在两种基于对抗图像检测的高级防御模型上的表现，这两种方法为特征压缩（Feature squeezing, FS, Xu et al., 2018）与化弱点为 strength（Turning a Weakness into a Strength, TWS, Hu et al., 2019）。我们使用它们的默认设置，检验不同方法在其上的检测率。对每种方法，使用在 $\varepsilon = 16/255$、3000 次梯度计算下生成的 5000 张对抗图像参与评估。检测率与检测后攻击成功率（attack success rate after detection, ASRD）列于表 15。ASRD 定义为成功攻击数除以 5000。两种检测器对 AOA 的检测率都低，但 AOA 的 ASRD 是最低的。表 15 表明 TAIG-R 在所有方法中拥有最高的 ASRD。

**表 9.** 非定向设定下 LinBP 不同修改位置的攻击成功率（%）。代理模型为 VGG19，攻击成功率由 100 次梯度计算得到。

| LinBP 位置 | ResNet | Inception | PNASNet | SENet | DenseNet | MobileNet | Average |
|---|---|---|---|---|---|---|---|
| 1 | 35.71 | 20.67 | 9.19 | 17.76 | 24.52 | 47.48 | 25.89 |
| 2 | 37.81 | 19.76 | 10.19 | 19.05 | 25.92 | 49.38 | 27.02 |
| 3 | 44.67 | 20.38 | 10.10 | 20.86 | 27.05 | 54.57 | 29.61 |
| 4 | 45.29 | 14.14 | 7.00 | 18.86 | 23.05 | 51.81 | 26.69 |
| 5 | 40.57 | 18.33 | 10.57 | 22.00 | 27.95 | 55.24 | 29.11 |
| 6 | 46.71 | 24.52 | 11.19 | 22.38 | 38.71 | 65.62 | 34.86 |
| 7 | 25.57 | 22.24 | 13.29 | 15.71 | 28.19 | 54.21 | 26.54 |
| 8 | 32.14 | 19.05 | 11.33 | 21.29 | 28.05 | 53.81 | 27.61 |
| 9 | 23.71 | 16.86 | 20.05 | 31.57 | 54.76 | 27.95 | 29.15 |
| 10 | 74.90 | 56.10 | 53.48 | 58.90 | 70.48 | 82.29 | 66.03 |
| 11 | 30.62 | 23.10 | 16.48 | 24.14 | 32.19 | 51.43 | 29.66 |
| 12 | 66.71 | 47.19 | 45.57 | 56.00 | 63.76 | 75.24 | 59.08 |
| 13 | 51.71 | 35.24 | 32.00 | 46.10 | 51.57 | 65.52 | 47.02 |
| 14 | 74.43 | 49.10 | 58.57 | 67.10 | 71.38 | 81.10 | 66.95 |
| 15 | 62.19 | 37.81 | 43.33 | 53.76 | 59.00 | 74.52 | 55.10 |
| 16 | 69.52 | 43.57 | 53.00 | 59.52 | 66.10 | 77.52 | 61.54 |

**表 10.** 以 VGG19 为代理模型、LinBP 使用最佳两个修改位置的攻击成功率（%）。攻击成功率由 3000 次梯度计算得到。

| LinBP 位置 | ResNet | Inception | PNASNet | SENet | DenseNet | MobileNet | Average |
|---|---|---|---|---|---|---|---|
| 10 | 83.16 | 67.70 | 64.76 | 67.68 | 80.74 | 88.12 | 75.36 |
| 14 | 79.32 | 51.58 | 59.80 | 73.42 | 74.32 | 85.70 | 70.69 |
| TAIG-R | 93.96 | 84.70 | 86.20 | 86.88 | 93.64 | 96.24 | 90.27 |

**表 11.** $\varepsilon = 16/255$ 非定向设定下 VT 与 Admix 使用 MIFGSM 与 NIFGSM 的成功率（%）。符号 ∗ 表示生成对抗样本的代理模型。

| 方法 | Inception∗ | PNASNet | SENet | DenseNet | MobilenNet | ResNet | Average |
|---|---|---|---|---|---|---|---|
| MI-Admix | 99.10 | 51.80 | 55.10 | 67.80 | 69.60 | 67.70 | 62.40 |
| MI-VT | 98.80 | 60.40 | 60.40 | 68.50 | 70.90 | 69.60 | 65.96 |
| NI-VT | 98.90 | 61.40 | 62.10 | 68.60 | 71.80 | 70.70 | 66.92 |
| TAIG-R | 100.00 | 65.30 | 64.60 | 79.90 | 82.90 | 79.80 | 74.50 |

**表 12.** 非定向设定下、与 TAIG-S 和 TAIG-R 相同梯度计算次数时 NI-VT 的攻击成功率（%）。符号 ∗ 表示生成对抗样本的代理模型。

| 方法 | ε | 梯度计算次数 | ResNet∗ | Inception | Pnasnet | Senet | Densenet | Mobilenet | Average |
|---|---|---|---|---|---|---|---|---|---|
| NI-VT | 4/255 | 600 | 94.40 | 14.06 | 6.16 | 5.88 | 16.12 | 23.54 | 13.15 |
| | 8/255 | 1500 | 95.20 | 31.82 | 18.28 | 18.50 | 37.58 | 42.00 | 29.64 |
| | 16/255 | 3000 | 96.20 | 61.22 | 46.56 | 47.78 | 65.16 | 70.10 | 58.16 |
| | 0.03 | 600 | 95.40 | 32.94 | 18.62 | 18.90 | 38.40 | 42.68 | 30.31 |
| | 0.05 | 1500 | 95.80 | 52.70 | 36.16 | 34.86 | 56.94 | 61.14 | 48.36 |
| | 0.1 | 3000 | 96.70 | 79.88 | 71.42 | 68.23 | 83.20 | 84.66 | 77.48 |
| TAIG-R | 4/255 | 600 | 99.96 | 17.04 | 8.66 | 11.60 | 35.38 | 37.28 | 21.99 |
| | 8/255 | 1500 | 100.00 | 45.44 | 34.00 | 41.62 | 73.72 | 73.86 | 53.73 |
| | 16/255 | 3000 | 100.00 | 84.30 | 78.82 | 84.72 | 97.00 | 95.90 | 88.15 |
| | 0.03 | 600 | 100.00 | 46.06 | 33.82 | 40.14 | 72.52 | 71.58 | 52.82 |
| | 0.05 | 1500 | 100.00 | 74.22 | 66.30 | 73.46 | 93.62 | 91.56 | 79.83 |
| | 0.1 | 3000 | 100.00 | 95.18 | 94.50 | 96.02 | 99.60 | 99.20 | 96.90 |

**表 13.** 非定向设定下不同组合的攻击成功率（%）。符号 ∗ 表示生成对抗样本的代理模型。

| 方法 | ε | ResNet∗ | Inception | Pnasnet | Senet | Densenet | Mobilenet | Average |
|---|---|---|---|---|---|---|---|---|
| ILA+IFGSM | 4/255 | 99.98 | 10.28 | 7.96 | 12.64 | 24.68 | 27.82 | 16.68 |
| | 8/255 | 100.00 | 27.16 | 26.08 | 38.94 | 55.84 | 58.42 | 41.29 |
| | 16/255 | 99.96 | 61.74 | 61.80 | 78.72 | 86.66 | 88.24 | 75.43 |
| ILA+TAIG-S | 4/255 | 99.94 | 11.96 | 6.78 | 13.32 | 27.84 | 32.26 | 18.43 |
| | 8/255 | 100.00 | 36.00 | 28.62 | 47.98 | 68.98 | 69.52 | 50.22 |
| | 16/255 | 100.00 | 75.98 | 72.76 | 88.62 | 95.06 | 95.18 | 85.52 |
| ILA+TAIG-R | 4/255 | 99.96 | 14.66 | 9.06 | 15.68 | 33.74 | 36.54 | 21.94 |
| | 8/255 | 100.00 | 42.56 | 35.10 | 52.14 | 73.82 | 74.68 | 55.66 |
| | 16/255 | 100.00 | 83.10 | 80.62 | 90.98 | 97.18 | 96.90 | 89.76 |
| LinBP+IFGSM | 4/255 | 99.96 | 10.08 | 6.82 | 11.76 | 27.50 | 29.42 | 17.12 |
| | 8/255 | 100.00 | 30.48 | 27.82 | 41.66 | 64.90 | 65.14 | 46.00 |
| | 16/255 | 100.00 | 72.38 | 72.50 | 85.28 | 94.12 | 93.88 | 83.63 |
| Linbp+TAIG-S | 4/255 | 99.66 | 14.30 | 7.32 | 12.32 | 33.88 | 36.96 | 20.96 |
| | 8/255 | 99.9 | 50.66 | 37.14 | 51.12 | 80.40 | 79.62 | 59.79 |
| | 16/255 | 99.98 | 91.58 | 87.92 | 93.24 | 99.10 | 98.44 | 94.06 |
| Linbp+TAIG-R | 4/255 | 99.70 | 21.24 | 12.52 | 18.10 | 43.12 | 46.46 | 28.29 |
| | 8/255 | 99.98 | 62.94 | 50.96 | 63.72 | 87.96 | 86.36 | 70.39 |
| | 16/255 | 99.98 | 95.52 | 94.20 | 96.78 | 99.58 | 99.08 | 97.03 |
| DI+MIFGSM | 4/255 | 99.94 | 8.56 | 5.80 | 7.08 | 19.80 | 20.98 | 12.44 |
| | 8/255 | 100.00 | 18.55 | 15.20 | 20.32 | 41.72 | 41.08 | 27.37 |
| | 16/255 | 100.00 | 39.32 | 38.12 | 47.74 | 70.06 | 68.00 | 52.65 |
| DI+MTAIG-S | 4/255 | 99.98 | 14.22 | 6.74 | 9.64 | 29.44 | 31.62 | 18.33 |
| | 8/255 | 100.00 | 35.76 | 22.60 | 31.56 | 61.40 | 62.00 | 42.66 |
| | 16/255 | 100.00 | 68.32 | 57.68 | 69.16 | 89.44 | 88.24 | 74.57 |
| DI+MTAIG-R | 4/255 | 99.96 | 21.32 | 12.26 | 15.30 | 40.62 | 43.38 | 26.58 |
| | 8/255 | 100.00 | 55.48 | 42.88 | 48.92 | 80.12 | 78.54 | 61.19 |
| | 16/255 | 100.00 | 89.50 | 85.72 | 89.16 | 98.00 | 97.26 | 91.93 |

**表 14.** 定向设定下不同组合的攻击成功率（%）。符号 ∗ 表示生成对抗样本的代理模型。

| 方法 | ε | ResNet∗ | Inception | PNASNet | SENet | DenseNet | MobilenNet | Average |
|---|---|---|---|---|---|---|---|---|
| ILA+IFGSM | 0.03 | 58.86 | 0.10 | 0.10 | 0.26 | 0.50 | 0.30 | 0.25 |
| | 0.05 | 28.90 | 0.30 | 0.46 | 0.50 | 1.20 | 0.70 | 0.63 |
| | 0.10 | 9.14 | 0.98 | 1.24 | 0.92 | 1.76 | 0.58 | 1.10 |
| ILA+TAIG-S | 0.03 | 63.34 | 0.32 | 0.72 | 0.86 | 2.34 | 1.10 | 1.07 |
| | 0.05 | 54.28 | 1.50 | 2.72 | 2.06 | 5.56 | 1.86 | 2.74 |
| | 0.10 | 25.16 | 3.70 | 6.00 | 2.36 | 6.92 | 1.68 | 4.13 |
| ILA+TAIG-R | 0.03 | 69.40 | 0.60 | 1.08 | 1.10 | 3.38 | 1.56 | 1.54 |
| | 0.05 | 62.92 | 2.74 | 5.38 | 3.58 | 9.36 | 2.80 | 4.77 |
| | 0.10 | 34.44 | 6.76 | 14.08 | 4.24 | 11.20 | 2.68 | 7.79 |
| LinBP+IFGSM | 0.03 | 98.68 | 0.04 | 0.10 | 0.28 | 1.02 | 0.58 | 0.40 |
| | 0.05 | 99.60 | 0.60 | 1.42 | 2.36 | 5.90 | 3.14 | 2.68 |
| | 0.10 | 99.60 | 4.84 | 7.96 | 9.54 | 17.52 | 9.18 | 9.81 |
| Linbp+TAIG-S | 0.03 | 67.40 | 0.50 | 0.72 | 0.74 | 3.90 | 1.78 | 1.53 |
| | 0.05 | 68.66 | 3.82 | 4.60 | 5.40 | 13.56 | 6.20 | 6.72 |
| | 0.10 | 65.42 | 11.50 | 15.28 | 11.02 | 23.20 | 12.32 | 14.66 |
| Linbp+TAIG-R | 0.03 | 62.54 | 1.18 | 1.56 | 1.80 | 6.64 | 3.48 | 2.93 |
| | 0.05 | 62.62 | 5.40 | 7.06 | 6.74 | 15.70 | 8.20 | 8.62 |
| | 0.10 | 51.98 | 10.34 | 13.58 | 9.30 | 19.90 | 10.76 | 12.78 |
| DI+MIFGSM | 0.03 | 99.84 | 0.02 | 0.02 | 0.02 | 0.08 | 0.16 | 0.06 |
| | 0.05 | 100.00 | 0.02 | 0.10 | 0.20 | 0.28 | 0.18 | 0.16 |
| | 0.10 | 100.00 | 0.28 | 0.72 | 0.88 | 1.66 | 0.56 | 0.82 |
| DI+MTAIG-S | 0.03 | 98.22 | 0.20 | 0.18 | 0.30 | 1.40 | 0.84 | 0.58 |
| | 0.05 | 98.36 | 0.84 | 1.02 | 1.36 | 4.50 | 1.94 | 1.93 |
| | 0.10 | 98.32 | 3.22 | 5.02 | 5.00 | 12.50 | 4.28 | 6.00 |
| DI+MTAIG-R | 0.03 | 97.66 | 0.92 | 1.36 | 1.34 | 5.08 | 2.54 | 2.25 |
| | 0.05 | 98.30 | 4.94 | 7.22 | 6.46 | 18.42 | 8.40 | 9.09 |
| | 0.10 | 98.14 | 17.58 | 29.40 | 18.88 | 38.66 | 18.70 | 24.64 |

**表 15.** 不同方法的检测率（%）与检测后攻击成功率（ASRD %）。

| 检测器 | TWS 检测率 | TWS ASRD | FS 检测率 | FS ASRD |
|---|---|---|---|---|
| 方法 | Detection rate | ASRD | Detection rate | ASRD |
| AOA | 5.72 | 31.66 | 4.28 | 4.71 |
| SI | 14.8 | 41.72 | 10.02 | 20.20 |
| NI-VT | 16.04 | 54.26 | 7.02 | 51.82 |
| LinBP | 49.46 | 31.36 | 15.04 | 57.58 |
| TAIG-S | 21.24 | 46.24 | 11.98 | 29.86 |
| TAIG-R | 21.16 | 68.52 | 12.22 | 67.58 |

## A.6 消融研究

本节研究采样点数的影响。本实验中 $\varepsilon$ 设为 8/255，从评估所用的 5000 张图像中采样 1000 张。（Sundararajan et al., 2017）指出，20 到 300 之间的采样点足以近似积分。遵循其建议，TAIG-S 的采样点数 $S$ 从 20 开始，每次测试增加 10。我们发现，随着采样点数增加，TAIG-S 的攻击成功率只是轻微波动，因此在 70 个采样点处停止，结果列于表 16。对 TAIG-R 沿用相同设置，转折点数目 $E$ 也从 20 开始、每次增加 10，路径中每段用一个采样点估计。我们发现，转折点数目增加时攻击成功率略有提升，但当转折点数目超过 50 时改善变缓，结果列于表 17。为研究每个线段中采样点数 $S$ 的影响，我们固定 $E = 20$，把 $S$ 从 1 变到 5。随着采样点数增加，攻击成功率略有提升，结果列于表 18。

**表 16.** 非定向设定下不同 $S$ 时 TAIG-S 的攻击成功率（%）。符号 ∗ 表示生成对抗样本的代理模型。

| S | ResNet∗ | Inception | PNASNet | SENet | DenseNet | MobileNet | Average |
|---|---|---|---|---|---|---|---|
| 20 | 100.00 | 25.00 | 15.50 | 23.70 | 50.40 | 52.80 | 33.48 |
| 30 | 100.00 | 25.70 | 15.40 | 23.50 | 50.70 | 52.70 | 33.60 |
| 40 | 100.00 | 25.70 | 14.60 | 25.60 | 50.80 | 52.80 | 33.90 |
| 50 | 100.00 | 25.30 | 15.40 | 24.40 | 49.60 | 51.80 | 33.30 |
| 60 | 100.00 | 25.80 | 14.70 | 22.80 | 50.90 | 53.00 | 33.44 |
| 70 | 100.00 | 24.70 | 15.60 | 24.00 | 49.20 | 52.90 | 33.28 |

**表 17.** 非定向设定下不同 $E$ 时 TAIG-R 的攻击成功率（%）。符号 ∗ 表示生成对抗样本的代理模型。

| E | ResNet∗ | Inception | PNASNet | SENet | DenseNet | MobileNet | Average |
|---|---|---|---|---|---|---|---|
| 20 | 100.00 | 44.50 | 34.70 | 42.10 | 71.20 | 72.60 | 53.02 |
| 30 | 100.00 | 45.50 | 36.20 | 44.60 | 73.10 | 73.70 | 54.62 |
| 40 | 100.00 | 46.60 | 36.10 | 43.90 | 74.20 | 75.00 | 55.16 |
| 50 | 100.00 | 47.50 | 36.40 | 45.70 | 75.70 | 75.30 | 56.12 |
| 60 | 100.00 | 48.30 | 36.80 | 44.80 | 75.30 | 75.90 | 56.22 |
| 70 | 100.00 | 47.80 | 37.30 | 44.50 | 75.60 | 75.00 | 56.04 |
| 80 | 100.00 | 47.50 | 37.40 | 46.10 | 76.10 | 75.50 | 56.52 |
| 90 | 100.00 | 48.30 | 37.50 | 45.70 | 76.70 | 76.10 | 56.86 |
| 100 | 100.00 | 47.40 | 37.50 | 45.90 | 77.20 | 76.30 | 56.86 |
| 150 | 100.00 | 47.70 | 37.90 | 46.00 | 76.30 | 76.40 | 56.86 |
| 200 | 100.00 | 47.40 | 37.90 | 46.00 | 77.40 | 75.70 | 56.88 |

**表 18.** 非定向设定下 $E = 20$ 时不同 $S$ 下 TAIG-R 的攻击成功率（%）。符号 ∗ 表示生成对抗样本的代理模型。

| S | ResNet∗ | Inception | PNASNet | SENet | DenseNet | MobileNet | Average |
|---|---|---|---|---|---|---|---|
| 1 | 100.00 | 44.50 | 34.70 | 42.10 | 71.20 | 72.60 | 53.02 |
| 2 | 100.00 | 45.70 | 34.10 | 41.90 | 73.10 | 72.60 | 53.48 |
| 3 | 100.00 | 45.60 | 35.60 | 43.90 | 74.00 | 74.10 | 54.64 |
| 4 | 100.00 | 45.40 | 34.80 | 43.30 | 74.20 | 74.00 | 54.34 |
| 5 | 100.00 | 46.90 | 35.20 | 44.80 | 75.50 | 74.40 | 55.36 |

## A.7 感知评估

本节在七个全参考客观质量指标上给出不同方法的感知评估：均方根误差（Root Mean Square Error, RMSE）、L0 距离、峰值信噪比（Peak-Signal-to-Noise-Ratio, PSNR）、结构相似度指数（Structural Similarity Index, SSIM, Wang et al., 2004）、视觉信息保真度（Visual Information Fidelity, VIFP, Sheikh & Bovik, 2006）、多尺度 SSIM 指数（Multi-Scale SSIM index, MS-SSIM, Wang et al., 2003）、通用质量指数（Universal Quality Index, UQI, Wang & Bovik, 2002）。本评估使用 1000 张图像，结果列于表 19。它表明这些方法的表现相近，TAIG-S 略优于其他方法。

**表 19.** 不同方法在参考客观质量指标上的感知评估。向上的箭头表示越高越好，向下的箭头表示越低越好。

| 方法 | ε | L0↓ | SSIM↑ | RMSE↓ | PSNR↑ | UQI↑ | VIFP↑ | MS-SSIM↑ |
|---|---|---|---|---|---|---|---|---|
| AOA | 8/255 | 0.968 | 0.913 | 0.027 | 31.36 | 0.973 | 0.988 | 0.969 |
| | 16/255 | 0.979 | 0.751 | 0.054 | 25.41 | 0.948 | 0.973 | 0.910 |
| SI | 8/255 | 0.973 | 0.921 | 0.026 | 31.65 | 0.975 | 0.981 | 0.971 |
| | 16/255 | 0.977 | 0.779 | 0.050 | 25.98 | 0.952 | 0.968 | 0.918 |
| NI-VT | 8/255 | 0.958 | 0.937 | 0.024 | 32.49 | 0.975 | 0.993 | 0.969 |
| | 16/255 | 0.966 | 0.824 | 0.045 | 27.02 | 0.955 | 0.987 | 0.911 |
| LinBP | 8/255 | 0.978 | 0.919 | 0.026 | 31.55 | 0.975 | 0.967 | 0.972 |
| | 16/255 | 0.983 | 0.767 | 0.052 | 25.76 | 0.950 | 0.923 | 0.914 |
| TAIG-S | 8/255 | 0.921 | 0.940 | 0.023 | 32.66 | 0.981 | 0.991 | 0.978 |
| | 16/255 | 0.937 | 0.846 | 0.041 | 27.67 | 0.965 | 0.995 | 0.942 |
| TAIG-R | 8/255 | 0.952 | 0.931 | 0.025 | 31.96 | 0.976 | 0.987 | 0.968 |
| | 16/255 | 0.968 | 0.805 | 0.049 | 26.16 | 0.953 | 0.997 | 0.906 |

## A.8 IG 与 RIG 的可视化

本节提供不同图像更多的 IG 与 RIG。图 5 是可视化所用的原图。图 6 与图 7 是来自不同网络的图 5(a) 与图 5(b) 的 IG 与 RIG。图 8 与图 9 是图 5(c) 与图 5(d) 攻击前后的 IG 与 RIG。

![page-23-image-01.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-01.png)
![page-23-image-02.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-02.png)
![page-23-image-03.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-03.png)
![page-23-image-04.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-04.png)

**图 5.** 原图。（a）（b）（c）（d）

**图 6.** 图 5(a) 来自 ResNet、MobileNet、SENet 与 Inception 的 IG 与 RIG（从左至右）。（a）IG（b）RIG

![page-23-image-05.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-05.png)
![page-23-image-06.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-06.png)
![page-23-image-07.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-07.png)
![page-23-image-08.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-08.png)
![page-23-image-09.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-09.png)
![page-23-image-10.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-10.png)
![page-23-image-11.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-11.png)
![page-23-image-12.png · PDF 第 23 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-23-image-12.png)

**图 7.** 图 5(b) 来自 ResNet、MobileNet、SENet 与 Inception 的 IG 与 RIG（从上至下）。（a）IG（b）RIG

![page-24-image-01.png · PDF 第 24 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-24-image-01.png)
![page-24-image-02.png · PDF 第 24 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-24-image-02.png)
![page-24-image-03.png · PDF 第 24 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-24-image-03.png)
![page-24-image-04.png · PDF 第 24 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-24-image-04.png)
![page-24-image-05.png · PDF 第 24 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-24-image-05.png)
![page-24-image-06.png · PDF 第 24 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-24-image-06.png)
![page-24-image-07.png · PDF 第 24 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-24-image-07.png)
![page-24-image-08.png · PDF 第 24 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-24-image-08.png)

**图 8.** 图 5(c) 中 (a) 原图、(b) 经 TAIG-S 攻击后的图像、(c) 经 TAIG-R 攻击后的图像的 IG 与 RIG。左列为 IG，右列为 RIG。

![page-25-image-01.png · PDF 第 25 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-25-image-01.png)
![page-25-image-02.png · PDF 第 25 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-25-image-02.png)
![page-25-image-03.png · PDF 第 25 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-25-image-03.png)
![page-25-image-04.png · PDF 第 25 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-25-image-04.png)
![page-25-image-05.png · PDF 第 25 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-25-image-05.png)
![page-25-image-06.png · PDF 第 25 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-25-image-06.png)

**图 9.** 图 5(d) 中 (a) 原图、(b) 经 TAIG-S 攻击后的图像、(c) 经 TAIG-R 攻击后的图像的 IG 与 RIG。左列为 IG，右列为 RIG。

![page-26-image-01.png · PDF 第 26 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-26-image-01.png)
![page-26-image-02.png · PDF 第 26 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-26-image-02.png)
![page-26-image-03.png · PDF 第 26 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-26-image-03.png)
![page-26-image-04.png · PDF 第 26 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-26-image-04.png)
![page-26-image-05.png · PDF 第 26 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-26-image-05.png)
![page-26-image-06.png · PDF 第 26 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-26-image-06.png)
