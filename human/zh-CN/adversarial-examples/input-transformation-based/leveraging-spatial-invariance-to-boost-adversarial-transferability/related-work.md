# 2. 相关工作

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/paper.pdf#page=2)

## 2.1 对抗攻击

自 Szegedy 等人 [26] 发现对抗样本以来，大量研究 [2, 6, 33] 相继提出，不断揭示 DNN 的脆弱性。其中，基于快速梯度符号法（Fast Gradient Sign Method，FGSM）[9] 的对抗攻击已被证明是最有效的方法之一。FGSM 是一种简单快速的白盒攻击方法。随后，Kurakin 等人提出了其迭代版本 I-FGSM [13]，提升了对抗样本在白盒攻击中的效果。

基于梯度的攻击方法通过对梯度做各种操作来提升对抗样本的可迁移性。Dong 等人 [6] 把优化算法中的动量概念引入 I-FGSM，提出 MI-FGSM，成功提升了可迁移性。Lin 等人 [17] 提出使用 Nesterov 加速梯度来保持梯度方向。Wang 等人 [34] 引入方差调节，通过考虑此前迭代的梯度方差来调整当前梯度。

除基于梯度的方法之外，输入变换类攻击 [19, 33, 35, 36, 43] 同样能显著增强对抗样本的可迁移性。多样化输入方法（Diverse Input Method，DIM）[40] 在把图像送入模型计算梯度之前对其进行随机填充。平移不变方法（Translation Invariant Method，TIM）[7] 利用平移不变性，用预定义的卷积核来近似平移后图像的梯度。频谱模拟攻击（Spectrum Simulation Attack，SSA）[19] 在空域施加高斯噪声、在频域施加随机掩码。结构不变攻击（Structure Invariant Attack，SIA）[36] 对每个图像块施加随机增强，在不损害图像内容的前提下生成更多样的图像。块打乱与旋转（Block Shuffle and Rotation，BSR）[33] 通过图像块的打乱与旋转破坏模型的注意力热力图，减小不同模型之间注意力分布的方差。

## 2.2 对抗防御

为应对对抗攻击带来的威胁，已有许多防御方法被提出，以降低模型对对抗样本的脆弱性。Liao 等人 [16] 提出高层表示引导去噪器（High-level representation Guided Denoiser，HGD），这是一种基于 U-Net 架构的对抗净化器。Xie 等人 [39] 采用随机缩放与填充来抵消对抗样本的影响。Guo 等人 [10] 利用 JPEG 压缩等多种输入图像变换来对抗样本进行反制。Nie 等人 [22] 利用扩散架构模型去除对抗扰动。Naseer 等人 [21] 使用自监督机制训练神经表示净化器（Neural Representation Purifier，NRP），以削弱对抗扰动的影响。Cohen 等人 [5] 提出随机平滑（Randomized Smoothing，RS），使得训练出的 ImageNet 分类器具有强鲁棒性保证。

除对输入做预处理之外，增强模型自身的鲁棒性是应对对抗样本的另一条有效途径。其中最有效的方法之一是对抗训练，即在训练过程中使用对抗样本。Goodfellow 等人 [9] 把对抗样本引入 MNIST 分类模型的训练。Tramèr 等人 [29] 提出集成对抗训练，使用在多个模型上生成的对抗样本，表现出很强的抗攻击鲁棒性。Wong 等人 [38] 探索了一种高效的对抗训练途径，即改用更弱、更便宜的对手，从而大幅降低成本。
