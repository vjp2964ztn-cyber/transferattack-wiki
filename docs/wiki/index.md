# TransferAttack 知识库

OKF v0.2 bundle。根目录即 Bundle 根，所有站内链接以 `/` 开头、相对本目录。

这个库要回答两类问题：**迁移攻击的方法到底怎么工作、在什么条件下不成立**（可追溯），以及**我自己怎么看这些工作**（可争议）。

## 目录

| 目录 | 放什么 | 起点 |
|---|---|---|
| `/methods/` | 攻击方法与变体，一篇一个 | [methods/index.md](/methods/index.md) |
| `/models/` | 代理模型与受害模型 | [models/index.md](/models/index.md) |
| `/papers/` | 读过的论文，按研究方向分二级目录 | [papers/index.md](/papers/index.md) |
| `/notes/` | 感悟与判断，可以是错的 | [notes/index.md](/notes/index.md) |
| `/hypotheses/` | 从感悟提炼出的可检验猜想 | [hypotheses/index.md](/hypotheses/index.md) |
| `/experiments/` | 单次实验记录 | [experiments/index.md](/experiments/index.md) |
| `/findings/` | 被实验验证过的结论 | [findings/index.md](/findings/index.md) |
| `/problems/` | 问题台账，agent 巡检产出 | [problems/index.md](/problems/index.md) |
| `/meta/` | 格式约定、代码地图、模板 | [meta/index.md](/meta/index.md) |

## 根级概念

| 文件 | 内容 |
|---|---|
| [scope.md](/scope.md) | 覆盖范围与边界 |
| [glossary.md](/glossary.md) | 术语表（统一用词，防检索漏召回） |

## 信任等级

OKF 不存主观评分，只存客观信号：`verified` 里**谁**核过。消费方自己推断能信多少。

| 等级 | 判定条件 | 在本库的含义 |
|---|---|---|
| unverified | 没有 `verified` 键 | 写了但没人核过，包括所有 stub |
| machine-confirmed | 只有 `agent/` 或 `process:` 验证者 | agent 对着论文公式或代码核过 |
| human-reviewed | 存在 `human:` 验证者 | 你本人过过一遍 |

**agent 引用时的硬规则**：`status: draft` 或 unverified 的页面，只能作为线索引用，必须标注"未核"。`status: deprecated` 的页面不得作为当前结论的依据。

## 知识怎么长大

```
感悟 (notes/)  →  猜想 (hypotheses/)  →  实验 (experiments/)  →  结论 (findings/)
     ↑                                                                    │
     └──────────────── 被推翻就回退，并记一条 problems/ ───────────────────┘
```

- `notes/` 允许没依据、允许错。它是思考的草稿区。
- `hypotheses/` 必须写清**怎么验证**和**什么结果算不成立**，否则不许进。
- `findings/` 必须有实验支撑，且写清反例边界。

这条链的意义：感悟不当结论用，但也不烂在笔记里——能被检验的往上走，走不通的留在原地下结论"此路不通"，本身就是知识。

## 变更历史

见 [log.md](/log.md)。

## 工具

```bash
python3 scripts/wiki_check.py          # 机械检查
python3 scripts/gen_stubs.py --dry-run # 看会补哪些占位页
```
