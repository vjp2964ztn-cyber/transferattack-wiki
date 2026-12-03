# IV. 实验

[中文目录](index.md) · [原始 PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/paper.pdf#page=5)

## A. 实验设置

**数据集。** 我们使用 ImageNet 数据集 [86] 验证集中的 5,000 张图像来评估所提出的 LI-Boost，用于图像分类任务，覆盖 1,000 个类别。对于图像描述任务，考虑到视觉语言模型（VLM）的计算开销更高，我们从上述 5,000 张图像中进一步均匀随机选取 1,000 张。

**模型。** 为验证其有效性，我们采用多种架构作为受害模型，包括五个 CNN，即 ResNet-50（RN-50）[1]、Inception-v3（Inc-v3）[4]、MobileNet-v3-large（MN-v3）[87]、DenseNet-121（DN-121）[5]、FasterNet-M（FSNet）[88]，以及四个 ViT，即 ViT-B16（ViT）[6]、PiT-B（PiT）[89]、Visformer-Small（Visformer）[90]、Swin-Tiny-Patch4-Window7（Swin）[91]。为进一步证实 LI-Boost 的有效性，我们还考虑若干防御机制，包括三个对抗训练防御模型，即 Inc-v3ens3 [75]、Inc-v3ens4 [75] 与 IncRes-v2ens [75]，以及六种最先进的防御方法，即 AT [76]、HGD [78]、RS [21]、NRP [22]、DiffPure [79] 与 MIMIR [80]。

为评估所提方法在真实世界中的影响，我们在三个广泛部署的商业视觉 API 系统上测试其有效性，包括百度、阿里巴巴与腾讯。我们还在十二个具有代表性的视觉语言模型上开展图像分类实验，包括六个开源 VLM，即 Qwen3-VL [92]、Qwen2.5-VL [93]、LLaVA-OneVision（LLaVA）[94]、Phi3.5-vision（Phi3.5）[95]、Intern-VL-3.5（Intern-VL）[96]、GLM-4.6V（GLM-V）[97]，以及六个广泛使用的商业闭源 VLM，即 GPT-4o [98]、GPT-5.2 [99]、Gemini-2.0-flash（Gemini）[100]、Claude-sonnet-4-5（Claude-s）[101]、Claude-opus-4-5（Claude-o）[101] 与 Grok-4-fast（Grok）[102]。此外，评估还扩展到图像描述任务，专门针对这六个闭源模型，以考察其脆弱性。

**基线。** 为评估 LI-Boost 的通用性，我们建立若干基线，涵盖多个类别的基于迁移的攻击，包括基于梯度的攻击（MI-FGSM [24]、VMI-FGSM [26]、PGN [59]、MUMODIG [60]）、基于输入变换的攻击（DIM [29]、Admix [30]、SIA [62]、BSR [31]、SID [63]）、与模型相关的攻击（SGM [27]、Linbp [33]、BPA [34]、VDC [54]、FPR [64]）、先进目标函数（ILA [35]、FIA [28]、ILPD [36]、BFA [66]）以及集成攻击 [24]。为保持一致与公平，我们在所有实验中采用 MI-FGSM 作为默认骨干基线。

**评估。** 我们采用攻击成功率来评估攻击的效果。为确保不同攻击之间的公平一致比较，我们采用统一的攻击设置：扰动预算 ε = 16/255、迭代次数 T = 10、步长 α = ε/T、衰减因子 µ = 1.0。我们采用 k = 6、N = 30，并使用对数分布对为 LI-Boost 平移后的扰动进行采样。所有基线均采用其原论文中的默认参数，详见补充材料；所有实验都在配备八块 H20 GPU 的服务器上进行。大多数模型的输入图像被预处理为 224×224 分辨率，而 Inc-v3 依据其架构要求设为 299×299。

**表 2.** 各类基于梯度的攻击加入/不加入 LI-Boost 时，在九个常规训练模型与九种防御机制上的攻击成功率（%）。对抗样本在 RN-50 上生成。\* 表示白盒模型。最优结果加粗，含 LI-Boost 的方法以灰色高亮。（见 PDF 第 5 页；本表在 PDF 中为位图，抽取文本的行列不可靠，逐格数值须回看原文）

**表 3.** 各类基于输入变换的攻击加入/不加入 LI-Boost 时，在九个常规训练模型与九种防御机制上的攻击成功率（%）。对抗样本在 RN-50 上生成。\* 表示白盒模型。最优结果加粗，含 LI-Boost 的方法以灰色高亮。（见 PDF 第 5 页；本表在 PDF 中为位图，抽取文本的行列不可靠，逐格数值须回看原文）

## B. 评估基于梯度的攻击

为验证所提 LI-Boost 的有效性，我们首先将其集成到多种基于梯度的攻击中，即 MI-FGSM、VMI-FGSM、PGN 与 MUMODIG。我们在 RN-50 上生成对抗样本，并在其他 CNN、ViT 与防御机制上评估迁移性。结果汇总于表 2，使用其他代理模型的结果见补充材料。

可以看到，LI-Boost 显著提升了 RN-50 上的白盒攻击性能，凸显了提升局部不变性以强化对抗扰动的优势。在黑盒性能方面，MI-FGSM 在基线方法中迁移性最低，而 VMI-FGSM、PGN 与 MUMODIG 展现出明显更强的攻击能力。值得注意的是，LI-Boost 在 CNN 与 ViT 架构上都能持续带来提升。平均而言，攻击成功率显著提高，MI-FGSM、VMI-FGSM、PGN 与 MUMODIG 分别提升 9.7%、11.9%、4.7% 与 12.2%。此外，即使面对鲁棒的防御机制，LI-Boost 也显著增强攻击性能。例如，LI-Boost-PGN 在全部六种所评估的防御方法下都保持领先，对 NRP 的攻击成功率达到 84.8%，对 DiffPure 达到 65.4%；即使面对 SOTA 方法 MIMIR，仍比基线高出 3.5%。这些一致的增益凸显了 LI-Boost 在不同模型架构与防御策略上的有效性与泛化性，揭示了现有防御的局限，并对基于迁移的对抗攻击下的模型鲁棒性提出了新的关键担忧。

## C. 评估基于输入变换的攻击

为评估 LI-Boost 的通用性，我们将其与五种突出的基于输入变换的攻击集成，即 DIM、Admix、SIA、BSR 与 SID。如表 3 所示，LI-Boost 显著提升白盒攻击的性能，达到约 100.0% 的近完美成功率。这进一步印证了提升局部不变性可强化对抗攻击的假设。在黑盒设置下，LI-Boost 持续提升各类基于输入变换的攻击的性能。总体而言，在常规训练模型上，集成 LI-Boost 相对基线方法带来显著的性能增益：DIM 提升 8.6%~15.1%，Admix 提升 8.9%~19.3%，SIA 提升 3.9%~20.5%，BSR 提升 2.1%~17.5%，SID 提升 2.4%~13.2%。此外，经 LI-Boost 增强的攻击在多种防御机制下表现出更强的鲁棒性。例如，在攻击 IncRes-v2ens 模型时，Admix 与 LI-Boost 协同后提升 19.5%；LI-Boost-SID 在 Inc-v3ens4 上取得 91.3% 的强劲成功率，相较原始基线是令人瞩目的进步。此外，使用其他代理模型的结果见补充材料。这些显著提升不仅凸显了 LI-Boost 在增强跨多种攻击场景迁移性方面的卓越效果，也强化了局部不变性在提升对抗样本跨模型泛化能力方面的策略价值——这些样本在严苛的黑盒约束下依然有效。

## D. 评估与模型相关的攻击

为评估 LI-Boost 在与模型相关的攻击中的效果，我们将其与五种突出方法集成，即面向 CNN 的 SGM、Linbp、BPA，以及面向 ViT 的 VDC、FPR。表 4 给出的实验结果表明，经 LI-Boost 增强的攻击不仅在白盒设置下保持高成功率，在黑盒场景下也相较基线方法取得显著提升：SGM 提升 14.1%~24.2%，Linbp 提升 5.6%~23.4%，BPA 提升 2.0%~10.4%，VDC 提升 5.3%~11.5%，FPR 提升 6.0%~12.3%。这些结果表明，LI-Boost 以可观幅度显著优于基线。此外，LI-Boost 在所评估的防御策略上取得了更高的成功率。这些发现凸显了 LI-Boost 在增强对抗攻击方面的有效性，表明局部不变性是克服模型特定架构边界的关键机制。

**表 4.** 各类与模型相关的攻击加入/不加入 LI-Boost 时，在九个常规训练模型与九种防御机制上的攻击成功率（%）。对抗样本在 RN-50 上生成，VDC 与 FPR 除外，二者基于 ViT。\* 表示白盒模型。最优结果加粗，含 LI-Boost 的方法以灰色高亮。（见 PDF 第 6 页；本表在 PDF 中为位图，抽取文本的行列不可靠，逐格数值须回看原文）

## E. 评估先进目标函数

为验证 LI-Boost 在先进目标函数中的有效性，我们将 LI-Boost 与 ILA、FIA、ILPD 及 BFA 集成。结果列于表 5。从表中可见，在白盒设置下，LI-Boost 使 ILA 与 FIA 的成功率分别显著提升 3.2% 与 11.8%，同时保持 ILPD 与 BFA 的性能。在黑盒设置下，ILA 在三种基线方法中表现最弱，而 FIA、ILPD 与 BFA 展现出更优的效果。值得注意的是，LI-Boost 在 CNN 与 ViT 上都大幅提升攻击性能。具体而言，ILA、FIA、ILPD 与 BFA 的提升幅度分别为 3.2%~22.2%、5.8%~22.8%、3.6%~6.3% 与 1.5%~7.8%。此外，我们评估了针对不同防御的攻击性能，LI-Boost 仍能提升基线的表现。例如，ILPD 的平均成功率为 42.7%，而 LI-Boost-ILPD 达到 47.3%。这些性能提升令人信服地说明，LI-Boost 能显著提升对抗迁移性，并进一步验证了局部不变性是保证攻击效力的基础。

> 译注：原文此处称「三种基线方法」，但本段开列的基线为 ILA、FIA、ILPD、BFA 四种。此处照译，未作改动。

**表 5.** 各类先进目标函数加入/不加入 LI-Boost 时，在九个常规训练模型与九种防御机制上的攻击成功率（%）。对抗样本在 RN-50 上生成。\* 表示白盒模型。最优结果加粗，含 LI-Boost 的方法以灰色高亮。（见 PDF 第 6 页；本表在 PDF 中为位图，抽取文本的行列不可靠，逐格数值须回看原文）

## F. 评估集成攻击

为进一步验证本方法的效果，我们采用 MI-FGSM [24] 中的集成攻击，即融合多个模型的 logit 输出。我们使用九个加入/不加入 LI-Boost 的基线，在 RN-50、Inc-v3、MN-v3 与 DN-121 上生成对抗样本，所有集成模型均被赋予相同权重。如表 6 所示，实证结果表明，基线方法与 LI-Boost 集成后其对抗迁移性持续增强。增强后的方法不仅在白盒场景下表现出更高的攻击成功率，在黑盒设置下也展现出显著的性能增益。此外，在九种代表性防御机制上的全面评估凸显了本方法的有效性。这种跨多种基线的一致提升表明，LI-Boost 能进一步释放集成攻击的潜力，确保对各种黑盒模型与攻击场景具有更高的迁移性能。

**表 6.** 各类集成攻击加入/不加入 LI-Boost 时，在九个常规训练模型与九种防御机制上的攻击成功率（%）。对抗样本在 RN-50、Inc-v3、MN-v3 与 DN-121 上生成。\* 表示白盒模型。最优结果加粗，含 LI-Boost 的方法以灰色高亮。（见 PDF 第 7 页；本表在 PDF 中为位图，抽取文本的行列不可靠，逐格数值须回看原文）

## G. 对商业视觉 API 系统的实际威胁

为进一步验证 LI-Boost 的效果并考察其在商业视觉 API 系统中的实际安全影响，我们评估本方法针对三个代表性系统的迁移性。如表 7 所示，集成 LI-Boost 在所有方法与平台上都持续提升 Top-1 与 Top-5 攻击成功率。例如，与 MI-FGSM 集成时，LI-Boost 将平均 Top-1 攻击成功率从 55.4% 提升至 63.7%。值得注意的是，LI-Boost-BPA 表现最强，平均 Top-1 成功率为 87.6%，平均 Top-5 成功率为 71.9%。具体而言，LI-Boost-BSR 在阿里巴巴平台上取得 92.5% 的最高 Top-1 攻击成功率，凸显了其对商业视觉 API 系统的重大威胁。

此外，在更严格的 Top-5 准则下，本方法的效果更为明显。一个典型例子是 LI-Boost-ILA，在攻击阿里巴巴视觉 API 系统时，将攻击成功率从基线 11.6% 提升至 31.1%，接近三倍。这一显著增益表明，LI-Boost 能有效「复活」相对较弱的攻击者，使其能够绕过商业视觉 API 服务系统的鲁棒防御机制。此外，我们还在补充材料中给出了针对阿里巴巴视觉 API 的样本可视化。这些一致的提升凸显了 LI-Boost 在欺骗黑盒商业图像识别模型预测方面的有效性，以及 LI-Boost 所揭示的、对顶级商业视觉 API 系统完整性的重大安全风险。

**表 7.** 各类对抗攻击针对三个商业视觉 API 系统的攻击成功率（%）。最后两列表示跨所有平台（百度、阿里巴巴、腾讯）的平均成功率。最优结果加粗，含 LI-Boost 的方法以灰色高亮。代理模型为 RN-50。（见 PDF 第 8 页；本表在 PDF 中为位图，抽取文本的行列不可靠，逐格数值须回看原文）

## H. 对视觉语言模型的实际威胁

为进一步验证 LI-Boost 的通用性，我们在视觉语言模型（VLM）上评估其攻击效果。我们首先在涉及十二个 VLM 的图像分类任务上开展实验。对抗样本在 RN-50 骨干上、使用 MI-FGSM、BSR、ILA、BPA 及其对应的 LI-Boost 增强版本生成。这些对抗样本随后被迁移到各 VLM，要求其识别每张图像中的主要物体。分类用的提示如图 3 所示，定量攻击结果报告于表 8，表明经 LI-Boost 增强的攻击在图像分类任务上具有更优的迁移性。具体而言，LI-Boost 在全部十二个所评估的 VLM 上持续提升所有基线方法的攻击成功率。例如，LI-Boost 将 BSR 的平均攻击成功率从 58.6% 提升至 66.5%，对应 7.9% 的绝对提升。这些在开源与闭源模型上的一致增强表明，LI-Boost 有效利用了与模型无关的对抗特征，从而提升了迁移性。

**图 3.** 图像分类任务的提示。（见 PDF 第 8 页）

**表 8.** 四种攻击加入/不加入 LI-Boost 时，在六个开源与六个闭源 VLM 上图像分类任务的攻击成功率（%）。最优结果加粗，含 LI-Boost 的方法以灰色高亮。对抗样本在 RN-50 上生成。（见 PDF 第 9 页；本表在 PDF 中为位图，抽取文本的行列不可靠，逐格数值须回看原文）

此外，为定性说明 LI-Boost 的影响，我们在最先进的开源 VLM 即 Qwen3-VL 上给出可视化与结果，如图 4 所示。原始 MI-FGSM 未能欺骗该模型，产生的预测与真值标签一致，而 LI-Boost-MI 持续引发显著的误分类。这些示例凸显了 LI-Boost 增强方法的强大攻击能力。

**图 4.** 干净图像、经 MI-FGSM 与 LI-Boost-MI 生成、针对 RN-50 的对抗样本在 Qwen3-VL 分类任务上的可视化与比较。绿色文字表示真值标签，灰色文字表示 MI-FGSM 样本失败的结果，红色文字表示 LI-Boost-MI 造成的误分类。（见 PDF 第 8 页）

此外，为评估本方法的跨任务泛化性，我们将评估扩展到图像描述。我们采用 LLM-as-a-judge 框架 [103]，用 GPT-4o 量化干净图像与对抗图像所生成描述之间的语义偏移。评估用的提示如图 5 所示；若得分低于 8，则视为攻击成功，表示多模态语义对齐遭到严重破坏。表 9 表明，LI-Boost 持续优于所有基线攻击。例如，LI-Boost-BPA 将平均攻击成功率提升 11.4%，而 LI-Boost-BSR 在 Grok 上达到 84.3% 的最高攻击成功率。如图 6 所示，定性结果进一步凸显了这一效果：原始 BSR 仅造成轻微的属性错误，而 LI-Boost-BSR 触发完全的语义崩塌，迫使模型生成完全不相关的描述。补充材料中在 Claude-o 上的类似结果证实，在基线失效之处，LI-Boost 仍能持续引发深层的语义偏移。这些发现暴露了当前 VLM 的安全漏洞，凸显了对更鲁棒对齐的需求。

**图 5.** 图像描述任务的提示。（见 PDF 第 9 页）

**图 6.** 干净图像及其对抗样本的可视化，描述由 Grok 生成。绿色文字表示真值或良性描述，灰色文字表示 BSR 未能引发显著语义变化的结果，红色文字突出 LI-Boost-BSR 所造成的显著语义偏移。（见 PDF 第 9 页）

**表 9.** 不同对抗方法在图像描述任务上针对各商业 VLM 的攻击成功率（%）。最优结果加粗，含 LI-Boost 的方法以灰色高亮。代理模型为 RN-50。（见 PDF 第 9 页；本表在 PDF 中为位图，抽取文本的行列不可靠，逐格数值须回看原文）

## I. 消融研究

为更深入地理解 LI-Boost，我们开展一系列消融实验，研究超参数的影响，即随机采样分布、采样扰动数量 N 与平移像素上界 k。所有对抗样本均在 RN-50 上生成。默认设置为 N = 30、k = 6，采样采用对数分布。

**关于采样分布。** 直观上，较小邻域内的局部不变性比较大邻域内的局部不变性更重要，因此采样分布的选择至关重要。为探究采样分布的影响，我们采用如图 7a 所示的三种不同分布，细节见补充材料。如图 7b 所示，均匀分布的性能最弱，因为它未能区分不同的平移像素。尽管如此，它仍大幅超过 MI-FGSM，凸显了 LI-Boost 的优越性。正态分布与对数分布都取得了更好的攻击性能，因为它们对不同平移像素赋予了不同层级的重视。然而，使用正态分布时白盒效果仍有所下降。在三种所比较的分布中，对数分布取得了最佳实验性能，因为相较正态分布，它在强调较小邻域与保持较大平移像素的覆盖之间取得了平衡。

**关于采样扰动数量 N。** 我们用不同的 N 测试 LI-Boost-MI，分析其对攻击性能的影响。如图 8a 所示，N 越大攻击性能提升越显著，但在 N = 30 之后呈现收益递减。考虑到式 (7) 所示梯度计算带来的开销增长，我们在实验中经验性地选择 N = 30。

**关于平移像素上界 k。** 我们使用不同的 k（即平移像素上界）运行 LI-Boost-MI，探究其对对抗攻击性能的影响。图 8b 表明，即使 k = 1，本方法也已优于 MI-FGSM，凸显了其更优的迁移性。攻击性能在 k = 6 时达到峰值，说明局部不变性显著增强了对抗迁移性。然而，k 过大时性能下降，因为在更宽的搜索空间内构造有效扰动变得愈发困难。因此，我们设 k = 6，以在白盒攻击强度与黑盒迁移性之间取得最佳平衡。

**图 7.** 不同采样分布的消融研究：(a) 所采用的均匀、正态与对数三种分布的概率分布；(b) MI-FGSM 与 LI-Boost-MI 在九个模型上使用三种分布的攻击成功率（%）。（见 PDF 第 10 页）

**图 8.** 九个模型上不同超参数 N 与 k 的攻击成功率（%）。对抗样本由 LI-Boost-MI 在 RN-50 上生成：(a) 超参数 N；(b) 超参数 k。（见 PDF 第 10 页）

## J. 与 TIM 的比较与差异

平移不变方法（TIM）[104] 是一篇提升对抗迁移性的密切相关工作。我们的方法与 TIM 之间存在诸多差异。

TIM 将迁移失败归因于对抗样本与代理模型的判别区域紧密耦合。由于不同模型关注不同区域，对抗样本的迁移效果较差。为缓解这一问题，TIM 优化如下目标：

$$
\delta^{*} = \arg\max_{\|\delta\|_p \le \epsilon} \sum_{i,j} w_{ij}\left(J\left(\Gamma(x+\delta, i, j), y; \theta\right)\right), \tag{8}
$$

其中 Γ(x+δ, i, j) 将 x+δ 沿两个维度平移 i 与 j 个像素，w_ij 是损失的权重。为求解该目标，TIM 利用卷积神经网络的平移不变性 [105] 先验，并用预定义的核对梯度进行平滑。

而 LI-Boost 将失败归因于扰动本身。扰动 δ 缺乏自然图像所具有的局部不变性，在小的空间位移下即崩塌，而自然图像在相同位移下仍保持其语义。为把类自然图像的空间稳定性注入扰动，LI-Boost 因此固定干净图像 x、只平移 δ，然后在其局部邻域上对梯度求平均：

$$
\delta^{*} = \arg\max_{\|\delta\|_p \le \epsilon} \mathbb{E}_{\delta' \in \mathcal{N}_k(\delta)}\left[J\left(x+\delta', y; \theta\right)\right], \tag{9}
$$

其中 N_k(δ) 表示 δ 在对数分布平移下的空间邻域，x 保持不变。因此，TIM 与 LI-Boost 在动机、优化目标与方法论上都有实质差异。

为进一步实证验证 TIM 与 LI-Boost 的差异，我们还在表 10 中报告结果。可以看到，LI-Boost-TIM 保持了白盒攻击有效性，并以可观幅度提升迁移性，证实了 LI-Boost 的优越性、与 TIM 的差异，以及两种先验之间具有互补性。

**表 10.** TIM 加入/不加入 LI-Boost 在九个模型上的攻击成功率（%）。在单模型设置下，对抗样本分别在 RN-50、Inc-v3、MN-v3、DN-121、FSNet、ViT、PiT、Visformer 与 Swin 上生成；在集成设置下，采用 RN-50、Inc-v3、MN-v3 与 DN-121 作为代理模型。\* 表示白盒模型。（见 PDF 第 11 页；本表在 PDF 中为位图，抽取文本的行列不可靠，逐格数值须回看原文）

## K. 与 MI-FGSM 的等算力对比

为验证 LI-Boost 的增益源自局部不变性目标而非额外的梯度计算，我们给出等算力对比。我们选择 MI-FGSM 作为该对比的基线，因为它在动量累积之外不引入任何辅助机制，是把额外梯度计算的影响与局部不变性目标的影响隔离开来的最干净的设置。MI-FGSM（300 次迭代）对每个样本执行 300 次梯度计算，与 LI-Boost-MI（N = 30、10 次迭代）的总计算量相匹配。所有实验均以 RN-50 作为代理模型。

如图 9 所示，把 MI-FGSM 从 10 次迭代增加到 300 次，在黑盒目标上带来的提升可忽略，甚至略有下降（例如 Inc-v3 从 34.5% 降至 30.4%），这与众所周知的过拟合现象一致：过多迭代使扰动过拟合代理模型而失去迁移性。相反，在相同算力预算下，LI-Boost-MI 在全部九个目标模型上都取得了显著更高的攻击成功率，证实性能增益归因于局部不变性目标本身，而非额外的梯度计算开销。

**图 9.** 等算力对比下的攻击成功率（%）。MI（300 次迭代）与 LI-Boost-MI（N = 30、10 次迭代）的总梯度计算量相匹配。对抗样本在 RN-50 上生成。（见 PDF 第 11 页）

## L. 不同扰动预算下的评估

为验证 LI-Boost 的增益在更小的扰动预算下依然成立，我们以 RN-50 作为代理模型，在 ε 从 4/255 到 14/255 的范围内评估 MI-FGSM 与 LI-Boost-MI。如图 10 所示，LI-Boost-MI 在每个预算下都持续超过 MI-FGSM，且差距随 ε 增大而扩大。值得注意的是，在 ε = 8/255、10/255 与 12/255 时，LI-Boost-MI 超过了 MI-FGSM 在下一个更大预算下的表现，即 LI-Boost 实际上多提供了 2/255 的扰动预算，说明 LI-Boost 更有效地利用了给定预算，而非受益于更大的扰动。

**图 10.** MI-FGSM 与 LI-Boost-MI 在不同扰动预算下的攻击成功率（%），在全部九个常规训练模型上取平均，代理模型为 RN-50。（见 PDF 第 11 页）

## M. 与基于输入变换的方法的正交性

基于输入变换的攻击都对复合输入 x+δ 施加变换，使模型所看到的整体视觉上下文多样化。LI-Boost 作用在扰动一侧，优化 δ 使其具有与自然图像空间一致性相符的局部不变结构。因此，LI-Boost 与基于输入变换的方法正交，二者结合能持续提升对抗迁移性。

# V. 进一步讨论

为进一步证实 LI-Boost 通过增强局部不变性来提升对抗迁移性，我们开展两项互补分析：局部不变性的直接测量与损失景观平坦度的评估。

首先，我们量化五种代表性攻击（即 MI-FGSM、BSR、BPA、ILA 与 FPR）加入/不加入 LI-Boost 时的局部不变性（k = 6）。如表 11 所示，LI-Boost 在所有基线上同时提升了局部不变性与攻击性能。这种一致的共同改善支持如下解释：增强的局部不变性与所观察到的迁移性增益相关联，并对其有所贡献。

其次，已知位于更平坦区域的对抗样本迁移效果更好，因为扰动在未见目标模型所引入的分布偏移下仍然有效 [59]。我们按式 (10) 测量零阶平均情况平坦度 [106]：

$$
R^{(0)}_{\xi}(x+\delta) = \mathbb{E}_{x' \sim \mathrm{Unif}(\mathcal{B}_{\xi})}\left[\left\|J(x') - J(x+\delta)\right\|_2\right], \tag{10}
$$

其中 B_ξ 表示以对抗样本 x+δ 为中心、半径为 ξ 的 ℓ∞ 球，通过蒙特卡洛采样 [85] 在 ξ=32/255 处以 20 个探测点近似，x′ 是 B_ξ 内均匀采样的 x+δ 的邻点。

如表 11 所报告，LI-Boost 在全部五个基线上持续降低 R^(0)_ξ，证实增强的局部不变性将优化引向更平坦的区域，从而提升迁移性。注意 R^(0)_ξ 度量的是绝对损失变化，且未在不同攻击之间做归一化：BSR 之类方法生成的扰动会引起更大的绝对损失值，从而使其基线 R^(0)_ξ 相对 MI-FGSM 等更简单的攻击偏高。因此，有意义的平坦度比较应放在各列内部进行，而 LI-Boost 相对其自身基线都带来 R^(0)_ξ 的一致下降。

此外，我们还报告五种代表性方法的单图运行时间（s/img）。本节的计时测量在单块 RTX 4090 GPU 上进行。从表 11 可以看到，应用 LI-Boost 会在每次迭代引入额外的计算开销。基于输入变换的攻击（如 BSR）开销更高，因为其内部增强机制天然依赖重复采样。尽管如此，该开销仍处于可接受范围内，使其成为提升对抗迁移性的实用方法。

**表 11.** 各攻击加入/不加入 LI-Boost 时的指标：九个常规训练模型上的平均攻击成功率（%）、局部不变性（k = 6）、平均情况平坦度 R^(0)_ξ 与时间消耗（s/img）。样本在 RN-50 上生成，FPR 除外，其在 ViT 上生成。（见 PDF 第 12 页；本表在 PDF 中为位图，抽取文本的行列不可靠，逐格数值须回看原文）

## 原文图片

本页原文图表在 PDF 中以整页位图存放，抽取产物是位图碎片而非独立插图，无法按图号逐张对应，故按归档顺序列出，供回看原文时定位。

![page-08-image-01.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-01.png)
![page-08-image-02.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-02.png)
![page-08-image-03.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-03.png)
![page-08-image-04.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-04.png)
![page-08-image-05.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-05.png)
![page-08-image-06.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-06.png)
![page-08-image-07.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-07.png)
![page-08-image-08.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-08.png)
![page-08-image-09.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-09.png)
![page-08-image-10.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-10.png)
![page-08-image-11.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-11.png)
![page-08-image-12.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-12.png)
![page-08-image-13.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-13.png)
![page-08-image-14.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-14.png)
![page-08-image-15.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-15.png)
![page-08-image-16.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-16.png)
![page-08-image-17.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-17.png)
![page-08-image-18.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-08-image-18.png)
![page-09-image-01.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-09-image-01.png)
![page-09-image-02.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-09-image-02.png)
![page-09-image-03.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/assets/page-09-image-03.png)
