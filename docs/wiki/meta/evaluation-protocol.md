---
type: Protocol
title: 评测协议
description: 数据集、数据划分、指标定义与复现最低要求，所有数字的口径来源。
tags: [meta, evaluation, reproducibility]
resource: repo://main.py
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:12:00+08:00
status: draft
stale_after: 2027-06-02T00:00:00+08:00
sources:
  - id: repo-readme
    resource: repo://README.md
    title: TransferAttack README
    author: Trustworthy-AI-Group
  - id: nips2017
    resource: https://www.kaggle.com/c/nips-2017-defense-against-adversarial-attack
    title: NIPS 2017 Adversarial Attack Competition dataset
---

# 评测协议

任何进 `/findings/` 的数字，都必须能在这里找到它对应的设置。设置没写清的数字不进结论层。

## 固定设置

| 项 | 值 | 出处 |
|---|---|---|
| 数据集 | ImageNet-compatible 1000 张（NIPS 2017 对抗赛子集） | [^repo-readme] |
| 筛选条件 | 每类一张，且能被采用的模型正确分类 | [^repo-readme] |
| 扰动预算 ε | 16/255（除非方法另有约定） | 各方法页 |
| 像素范围 | 归一化到 `[0,1]` 后加扰动，输出前 clip 回 `[0,1]` | 待核对 |
| 评估指标 | 受害模型上的 untargeted ASR | `/glossary` |
| 目标类（targeted） | 每张图随机采样并固定在 `labels.csv` | [^repo-readme] |

[^repo-readme]: TransferAttack README 的 Usage 段。
[^nips2017]: 该子集即 NIPS 2017 对抗赛所用 1000 张图，广泛用于跨论文对比。

## 指标定义

```
white-box ASR = 代理模型上攻击成功的比例
transfer ASR  = 受害模型上攻击成功的比例（代理模型不参与评估）
平均迁移率    = 各受害模型 transfer ASR 的算术平均
```

平均迁移率必须标注**对哪些模型平均**。不同论文的模型集合不同，裸比平均值无意义——这是本库最容易出现矛盾的地方。

## 待核对

跑通 `main.py` 后补实测值。核对完把 `status` 改 `stable`，并追加一条 `verified`。

- [ ] `--input_dir` 期望的像素数值范围与 dtype
- [ ] 对抗样本落盘编码方式（PNG uint8 截断会损失精度）
- [ ] 评估时是否重复归一化
- [ ] 默认 `--attack` 参数与方法类构造函数默认值是否一致
- [ ] 随机种子是否固定（`torch.manual_seed` / `np.random.seed` / `random.seed`）

## 一条实验记录的准入

见 [templates/experiment.md](/meta/templates/experiment.md)。缺字段的记录会被 `wiki_check.py` 记为告警，且不允许被 `/findings/` 引用。
