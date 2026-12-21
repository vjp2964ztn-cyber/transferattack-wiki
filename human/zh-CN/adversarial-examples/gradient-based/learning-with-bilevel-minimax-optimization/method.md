# 3 方法

[中文目录](index.md) · [原始 PDF 第 5 页](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=5)

## 3.1 预备知识

记 Dᵢ = (uᵢ, vᵢ) 为数据集 D = {(uᵢ, vᵢ)}ᵢ₌₁ᴹ 中的第 i 个数据对，Sω 表示参数为 ω ∈ Ω 的代理模型。在 Dᵢ 上的代理损失写作 Ls(Sω(uᵢ), vᵢ)。在原生迁移攻击（Vanilla Transfer Attack，VTA）[36] 中，目标是在扰动约束下最大化代理损失：

$$\max_{\phi\in\mathcal{C}}\Big\{L_s(\phi; S_\omega, D_i) := L_s(S_\omega(u_i+\phi), v_i)\Big\} \tag{1}$$

其中扰动 ϕ 被约束在 ℓq 范数球 C = {ϕ | ‖ϕ‖q ≤ ε} 内，通常通过 K 步投影梯度更新生成：

$$\phi_{k+1} \leftarrow \Pi_{\mathcal{C}}\big(\phi_k + \alpha\cdot\mathrm{sgn}(\nabla_\phi L_s(\phi_k; S_\omega, D_i))\big) \tag{2}$$

其中 k = 0, 1, …, K−1，α 为步长，Π_C 为投影算子，sgn(·) 为符号运算。我们记 IP 为 δ（即 ϕ₀ = δ），它作为扰动轨迹的种子。这种单层优化忽视了不同变量之间的相互作用，限制了泛化能力。

已有工作用鲁棒性相关的超参数 [55] 与自适应攻击预算 [38] 做过类似尝试。

**定位**。相比之下，据我们所知，我们的工作是最早把双层极小极大表述系统应用于基于迁移的黑盒攻击的工作之一，在一个优化方案中显式耦合三个变量，而不是把它们当作固定或独立的组件。

## 3.2 双层极小极大对抗迁移

如图 2 所示，BMAT 通过在双层极小极大层级下显式建模三者的三元耦合，区别于 VTA 范式。

### 双层与极小极大表述

**内层极小极大建模**。在攻击迭代过程中，那些利用鲁棒代理的通用梯度特征的扰动，往往在受害模型间具有更强的迁移性 [62]。受此启发，BMAT 首先引入一个关于 ϕ 与 ω 的内层极小极大目标 f：

$$\min_{\phi\in\mathcal{C}}\max_{\omega\in\Omega}\Big\{f(\phi,\omega) := -L_s(\phi, S_\omega; D_i) - \tau R(S_\omega; D_i)\Big\} \tag{3}$$

其中 R(Sω; Dᵢ) := Ls(Sω(uᵢ), vᵢ) 是关于 ω 的自然精度正则项，τ > 0 为平衡鲁棒性与自然精度的系数。与 VTA 针对固定预训练代理优化 ϕ 不同，这一表述联合适配代理与扰动，以培育用于跨架构迁移的通用梯度特征。

**双层建模**。IP 关键性地塑造攻击轨迹与 ϕ 的最终迁移性。VTA 只通过代理损失隐式评估迁移性，这可能使对抗样本过拟合代理特有的伪影。BMAT 不是启发式地选择 δ，而是利用伪代理模型 P 的反馈来优化 δ。实践中，P 通过复用可用的白盒代理（或其贝叶斯版本 [37]）实例化，不引入任何额外的受害模型访问，从而保持与 VTA 相同的威胁模型。记 Lp 为关于 P 的损失，则双层—极小极大问题为：

$$\min_{\delta\in\mathcal{C}}\Big\{F(\delta,\phi^*(\delta)) := -L_p(\phi^*(\delta); P, D_i)\Big\},\quad \phi^*(\delta) := \arg\min_{\phi\in\mathcal{C}}\max_{\omega\in\Omega} f(\phi,\omega),\;\text{s.t.}\; \phi_0=\delta \tag{4}$$

其中 ϕ*(δ) 表示式 (3) 在攻击轨迹以 ϕ₀ = δ 为种子时诱导的有限步内层响应，而非精确的全局极小值。因此外层目标在该局部轨迹响应上评估并据此更新 δ。这为学习 IP 提供了一个原理性机制，使其持续产生更强的迁移攻击：（i）内层执行面向鲁棒性的 (ϕ, ω) 适配；（ii）外层优化 δ 以进行轨迹播种并改善迁移性。

### 自下而上求解器

我们设计一个由 SWM 与 IGA 构成的自下而上求解器，与问题的层级结构对齐。

**Soft Weight Modulator（SWM）**。为高效求解式 (3)，我们引入 SWM，用一次反向传播联合更新 ϕ 与 ω。每次外层迭代以 ϕ₀ = δₜ 开始，用当前的初始化估计为扰动轨迹播种。SWM 随后执行 K̃ 步内层更新，以低成本联合优化 (ϕₖ, ωₖ)：

$$\begin{cases}\omega_{k+1} \\ \phi_{k+1}\end{cases} \leftarrow \begin{cases}\omega_k + \gamma\nabla_\omega f_k \\ \phi_k - \beta\nabla_\phi f_k\end{cases} \tag{5}$$

其中 fₖ := f(ϕₖ, ωₖ)。预训练代理 ω₀ 作为硬权重，ωₖ 是内层使用的软的、经适配的权重。在每次外层迭代（每个 batch）开始时，我们从干净代理恢复 ω₀，使 SWM 只做局部的、针对本次攻击的适配，不累积跨 batch 的、偏离原模型的漂移。这一设计在不引入额外反向传播的情况下，用面向鲁棒性的代理响应强化扰动。

**Implicit Gradient Approximator（IGA）**。外层 IP 优化的核心是对 δ 的超梯度计算 ∇δF(δ, ϕ*(δ))。展开完整的内层极小极大轨迹并穿越 {ϕₖ, ωₖ}ₖ₌₁ᴷ̃ 反向传播会带来高昂的计算与内存开销。BMAT 改用隐式梯度近似来计算关于 δ 的超梯度。由隐函数定理 [45]，在近似内层最优 ϕ*(δ) 处有：

$$\nabla_\delta F(\delta,\phi^*(\delta)) = (\nabla^2_{\delta\phi}f)^\top(\nabla^2_{\phi\phi}f)^{-1}\nabla_\phi F \tag{6}$$

可等价改写为：

$$\nabla_\delta F(\delta,\phi^*(\delta)) \approx (\nabla^2_{\delta\phi}f)^\top h,\quad \text{其中}\; \nabla^2_{\phi\phi}f\,h = \nabla_\phi F \tag{7}$$

这里 h 是由 ∇²ϕϕf 与 ∇ϕF 定义的线性系统的解。我们记求解器为 IGA(∇ϕF, ∇²ϕf)，它返回 h 以近似 ∇δF(ϕ_K̃(δ))，细节见算法 2。IGA 引入 Fletcher-Reeves 共轭梯度 [59]，避免显式 Hessian 与高阶反向传播，同时尊重双层极小极大的耦合。h 随后代入式 (7) 更新 δ。注意式 (6) 是理想化表达式；实践中我们采用阻尼版本 (∇²ϕϕf + ρI)⁻¹ 以确保局部可逆性与数值稳定性。

**用 IP 快速迁移**。为攻击未知受害模型，BMAT 以 ϕ₀ = δ_T 作为初始化执行标准迭代攻击。学到的 IP 加速收敛并持续产生比 VTA 更强的黑盒迁移。完整流程见算法 1。

### 算法

**算法 1：BMAT**
输入：外层步数 T、内层步数 K̃、攻击步数 K、代理 Sω、伪代理 P
1. // I：学习 IP
2. 初始化：IP δ₀，预训练权重 ω₀
3. for t = 0 to T−1 do
4. &nbsp;&nbsp;ϕ₀ ← δₜ // 用当前初始化为轨迹播种
5. &nbsp;&nbsp;// Soft Weight Modulator
6. &nbsp;&nbsp;for k = 0 to K̃−1 do
7. &nbsp;&nbsp;&nbsp;&nbsp;计算 ∇ϕfₖ、∇ωfₖ
8. &nbsp;&nbsp;&nbsp;&nbsp;按式 (5) 更新 ϕₖ、ωₖ
9. &nbsp;&nbsp;// Implicit Gradient Approximator
10. &nbsp;&nbsp;h ← IGA(∇ϕF(ϕ_K̃), ∇²ϕf(ϕ_K̃))
11. &nbsp;&nbsp;δₜ₊₁ ← Π_C(δₜ − α·sgn((∇²δϕf(ϕ_K̃))ᵀ h))
12. // II：用学到的 IP 快速迁移
13. ϕ₀ ← δ_T // 热启动
14. for k = 0 to K−1 do
15. &nbsp;&nbsp;ϕₖ₊₁ ← Π_C(ϕₖ + α·sgn(∇ϕLs(ϕₖ; Sω, Dᵢ)))
16. return 最终攻击 ϕ_K

**算法 2：计算 h 的 IGA**
1. 函数 IGA(∇ϕF, ∇²ϕf)：
输入：h₀ = 0，容差 ζ，最大迭代数 N
2. r₀ ← ∇ϕF，p₀ ← r₀
3. for ν = 0, 1, …, N do
4. &nbsp;&nbsp;ην ← (rνᵀ rν)/(pνᵀ(∇²ϕf·pν))
5. &nbsp;&nbsp;hν₊₁ ← hν + ην pν， rν₊₁ ← rν − ην(∇²ϕf·pν)
6. &nbsp;&nbsp;if ‖∇²ϕf·hν₊₁ − ∇ϕF‖₂ ≤ ζ then return hν₊₁
7. &nbsp;&nbsp;// Fletcher-Reeves 共轭
8. &nbsp;&nbsp;λν ← (rν₊₁ᵀ rν₊₁)/(rνᵀ rν)， pν₊₁ ← rν₊₁ + λν pν
9. return h_N

### 算法分析

这类双层极小极大表述在基于迁移的攻击中，其优化动态仍未被充分理解。受双层优化近期进展 [30,45,82] 启发，我们在标准表述下对正则化 BMAT 给出面向稳定性的分析：min_δ F(δ, ϕ*(δ), ω*(δ))，其中内层响应为 (ϕ*(δ), ω*(δ)) = arg min_ϕ max_ω f(ϕ, ω)。

**引理 1**：如下下降不等式成立：
F(δₜ₊₁, ϕₜ₊₁,K̃, ωₜ₊₁,K̃) ≤ F(δₜ, ϕₜ,K̃, ωₜ,K̃) − (α/2)‖∇δF(δₜ, ϕₜ,K̃, ωₜ,K̃)‖² + (α/2)ε²_IGA + (L_F α²/2)(G_F + ε_IGA)²

**引理 2**：BMAT 的内层更新（即 SWM）满足如下界：
‖ϕₜ₊₁,K̃ − ϕ*(δₜ₊₁)‖² ≤ (1 + β²L²ϕ)^K̃ ‖δₜ − ϕ*(δₜ₊₁)‖² + β²K̃ ε²ϕ，
‖ωₜ₊₁,K̃ − ω*(δₜ₊₁)‖² ≤ (1 + γ²L²ω)^K̃ ‖ω₀ − ω*(δₜ₊₁)‖² + γ²K̃ ε²ω。

**定理 1**：在步长 α = β = γ = c/√T（c > 0 为适当常数）下运行 BMAT T 次迭代后，存在常数 C > 0 与误差项 ε_IGA、ε⁽ᴷ̃⁾ϕ、ε⁽ᴷ̃⁾ω，使得
(1/(T+1)) Σₜ₌₀ᵀ ‖∇δF(δₜ, ϕₜ,K̃, ωₜ,K̃)‖² ≤ C/√T + ε²_IGA + (ε⁽ᴷ̃⁾ϕ)² + (ε⁽ᴷ̃⁾ω)²。

**译注**：式 (5) 中的 ωₖ 是「soft weights」（代理的可适配软权重），每 batch 从 ω₀ 恢复，不是把代理换成另一个预训练模型；这也是本篇归入 gradient-based 而非 model-related 的依据。式 (4) 的 ϕ*(δ) 是有限步内层响应而非精确全局最优。算法 1 第 14–15 行表明 Final transfer 阶段就是标准 I-FGSM 从 δ_T 热启动——这是全篇归属判断的关键。定理 1 是驻点界（O(1/√T)），不是迁移性的理论保证。
