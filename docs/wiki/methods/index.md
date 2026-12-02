# methods — 攻击方法

按方法族分组。状态列由 `coverage` 字段决定，不是手写。

| 分组 | 方法 | 数量 |
|---|---|---|
| 梯度类 | FGSM、I-FGSM、MI-FGSM、NI-FGSM、PI-FGSM、VMI-FGSM、VNI-FGSM、EMI-FGSM、AI-FGTM、GRA、GNP、MIG、FGSRA、ANDA、MEF | 15 |
| 输入变换类 | DIM、TIM、SIM、Admix、ODI/SU/IDAA | 5 |
| 目标函数类 | AA、PoTrip、Logit/Logit-Margin、CFM、FFT | 5 |
| 生成式 | TTP、M3D、AIM | 3 |
| 集成类 | SASD-WS、RFCoA | 2 |

## 梯度类

| 方法 | 一句话 | coverage | 页面 |
|---|---|---|---|
| FGSM | 单步 sign 梯度 | partial | [fgsm.md](/methods/fgsm.md) |
| I-FGSM | 多步迭代 + 投影 | partial | [i-fgsm.md](/methods/i-fgsm.md) |
| MI-FGSM | 动量累积稳定方向 | partial | [mi-fgsm.md](/methods/mi-fgsm.md) |
| NI-FGSM | Nesterov 前瞻梯度 | stub | [ni-fgsm.md](/methods/ni-fgsm.md) |
| PI-FGSM | 复用裁剪噪声、分块投影 | stub | [pi-fgsm.md](/methods/pi-fgsm.md) |
| VMI-FGSM | 邻域方差调优动量 | stub | [vmi-fgsm.md](/methods/vmi-fgsm.md) |
| VNI-FGSM | 方差调优 + Nesterov | stub | [vni-fgsm.md](/methods/vni-fgsm.md) |
| EMI-FGSM | 沿历史梯度方向采样 | stub | [emi-fgsm.md](/methods/emi-fgsm.md) |
| AI-FGTM | Adam + tanh 步长 | stub | [ai-fgtm.md](/methods/ai-fgtm.md) |
| GRA | 邻域平均梯度校正 | stub | [gra.md](/methods/gra.md) |
| GNP | 损失中加梯度范数惩罚 | stub | [gnp.md](/methods/gnp.md) |
| MIG | 积分梯度引导 | stub | [mig.md](/methods/mig.md) |
| FGSRA | 频域相似度加权 | stub | [fgsra.md](/methods/fgsra.md) |
| ANDA | 学习一个扰动分布 | stub | [anda.md](/methods/anda.md) |
| MEF | 最大化平坦对抗区域 | stub | [mef.md](/methods/mef.md) |

## 输入变换类

| 方法 | 一句话 | coverage | 页面 |
|---|---|---|---|
| DIM | 随机 resize + pad | stub | [dim.md](/methods/dim.md) |
| TIM | 高斯核平滑梯度 | partial | [tim.md](/methods/tim.md) |
| SIM | 多尺度梯度求和 | stub | [sim.md](/methods/sim.md) |
| Admix | 混入他类样本 | stub | [admix.md](/methods/admix.md) |
| ODI / SU / IDAA | 各类输入多样性变换 | stub | [odi.md](/methods/odi.md) |

## 目标函数类

| 方法 | 一句话 | coverage | 页面 |
|---|---|---|---|
| AA | RobustBench 引入的跨熵攻击 | stub | [aa.md](/methods/aa.md) |
| PoTrip | 三元组损失 | stub | [potrip.md](/methods/potrip.md) |
| Logit / Logit-Margin | 直接优化 logit 差 | stub | [logit.md](/methods/logit.md) |
| CFM | 干净特征混入 | stub | [cfm.md](/methods/cfm.md) |
| FFT | 频域攻击 | stub | [fft.md](/methods/fft.md) |

## 生成式与集成

| 方法 | 一句话 | coverage | 页面 |
|---|---|---|---|
| TTP | 目标类无关生成器 | stub | [ttp.md](/methods/ttp.md) |
| M3D | 3D 感知元学习生成器 | stub | [m3d.md](/methods/m3d.md) |
| AIM | 注意力激励操纵 | stub | [aim.md](/methods/aim.md) |
| SASD-WS | 频谱模拟 + 权重采样集成 | stub | [sasd-ws.md](/methods/sasd-ws.md) |
| RFCoA | 随机特征组合集成 | stub | [rfcoa.md](/methods/rfcoa.md) |

## 怎么补

按**被引用频次**补，不按目录顺序。先补在别的页面「与相邻方法的差异」里出现最多的：NI-FGSM、VMI-FGSM、DIM。它们补完之后，十几个页面的相对关系才立得住。

补一页的最低要求：`resource` 指向真实实现 + 至少一条带 `id` 的 `sources` + 六段齐全。三者缺一，`coverage` 保持 `stub`。
