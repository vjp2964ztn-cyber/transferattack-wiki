# 附录 A：PAM 算法

[中文目录](index.md) · [原始 PDF 第 11 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/path-augmented-method-pam/paper.pdf#page=11)

本节详细说明 PAM 算法，见算法 1。PAM 首先用语义预测器为从增强路径池中选出的每条增强路径预测语义比例，以约束路径长度；随后把沿所有受约束增强路径得到的增广图像组合起来构造对抗样本。

**算法 1：路径增强方法（PAM）**

```
输入：带参数 θ 的分类器 f，损失函数 J
输入：干净样本 x 及其真实标签 y
输入：扰动预算 ϵ，迭代次数 T
输入：增强路径池 X′
输入：语义预测器 SP(·)
输入：增强路径数 n 与尺度副本数 m

α = ϵ / T
x_adv_0 = x
r = SP(x)
for t = 0 to T − 1 do
    Grad = 0
    for j = 1 to n do
        for i = 1 to m do
            x_t^{i,j} = (1/2^i) · x_t^{adv} + (1 − 1/2^i) · r_j · x′_j
            Grad = Grad + ∇_x J(x_t^{i,j}, y; θ)
        end for
    end for
    x_{t+1}^{adv} = x_t^{adv} + α · sign(Grad)
end for
```
