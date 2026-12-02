---
type: Convention
title: 格式约定（OKF v0.2）
description: 本 bundle 对 OKF v0.2 的落地约定：必填字段、type 词表、来源引用、信任等级、过期策略。
tags: [meta, schema, okf]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:07:00+08:00
verified:
  - by: workbuddy/agent
    at: 2026-12-02T11:07:00+08:00
status: stable
stale_after: 2027-12-02T00:00:00+08:00
---

# 格式约定（OKF v0.2）

规范来源：Open Knowledge Format v0.2。凡是规范里写成 MUST 的，本文件不重复，只写本库的落地细节与扩展。

## Bundle 结构

```
docs/wiki/                 ← Bundle 根
├── index.md               ← 保留名：目录清单
├── log.md                 ← 保留名：变更历史
├── <concept>.md           ← 根级概念
└── <dir>/index.md + <concept>.md
```

`index.md` 与 `log.md` 是保留文件名，**不得**用作概念文档，因此也**不带 frontmatter 的 `type`**。其余每个 `.md` 都是概念，必须有 `type`。

## frontmatter

```yaml
---
type: AttackMethod              # 必填。规范唯一强制字段，取值见下方词表
title: MI-FGSM                  # 推荐
description: 一句话说清它改了什么  # 推荐。agent 靠这句判断是否要打开全文
resource: repo://transferattack/attack/gradient_method/mi_fgsm.py  # 推荐。底层资产的 URI
tags: [gradient-based, momentum]  # 推荐。横切分类与检索过滤
coverage: partial               # 本库扩展：stub | partial | full
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:05:00+08:00
verified:
  - by: workbuddy/agent
    at: 2026-12-02T11:05:00+08:00
status: draft                   # draft | stable | deprecated，缺省 stable
stale_after: 2027-06-02T00:00:00+08:00
---
```

### 时间格式

`generated.at`、`verified[].at`、`stale_after`、`sources[].last_modified` 一律 ISO 8601 **带时区偏移**：`2026-12-02T11:05:00+08:00`。没有时区的时间戳会在跨机器比较时出错。

### Actor 约定

| 形态 | 用于 | 例子 |
|---|---|---|
| `human:<handle>` | 人 | `human:owner` |
| `<name>/<model>` | Agent 或工具 | `workbuddy/agent` |
| `process:<job>` | 定时任务 | `process:nightly-wiki-check` |

把 `human:owner` 换成你自己的标识后全库替换一次即可。

### `coverage` 扩展字段

规范允许生产者加任意额外键（消费者必须容忍未知键）。本库用 `coverage` 补 OKF `status` 表达不了的一层：

| 值 | 含义 | agent 怎么用 |
|---|---|---|
| `stub` | 只有骨架，无可引用内容 | **不得作为依据**，只能当"此处待补"的线索 |
| `partial` | 有正文，未逐项核对 | 可作线索，引用时标注"未核" |
| `full` | 已与 `resource` 或 `sources` 逐项核对 | 可作依据 |

`coverage: stub` 与本库的"stub 占比"健康度指标直接对应。

### 问题页扩展字段

OKF 的 `status` 表达不了"问题处理到哪一步"，所以 `type: Problem` 的页面额外带三个键：

```yaml
problem_type: P-CONFLICT        # P-CONFLICT|P-UNSOURCED|P-GAP|P-STALE|P-BROKEN|P-AMBIG|P-RISK
problem_state: open             # open|confirmed|fixed|wontfix
severity: high                  # high|medium|low
resolution: <怎么验证的>         # problem_state=fixed 时必填
```

它们的取值与流转规则见 [problems/index.md](/problems/index.md)。OKF `status` 与之的对应：open/confirmed → `draft`，fixed → `stable`，wontfix → `deprecated`。

### 关联键

`relates_to` 是本库扩展的通用关联键（OKF 用 Markdown 链接表达关系，本库额外把"这条是从哪条来的"结构化）：

```yaml
relates_to:
  - /notes/dim-confound.md
  - /methods/mi-fgsm.md
```

用于 `Hypothesis ← Reflection`、`Experiment ← Hypothesis`、`Finding ← Experiment` 这条链。`sources` 记录**证据来源**，`relates_to` 记录**逻辑来路**，两者不要混用。

## type 词表

规范不集中注册 type，消费者须容忍未知值。本库只用下面这些，新类型要先加到本表：

| type | 目录 | 用途 |
|---|---|---|
| `AttackMethod` | `/methods/` | 攻击方法，一篇一个 |
| `Model` | `/models/` | 代理模型 / 受害模型 |
| `Paper` | `/papers/<方向>/` | 读过的论文笔记，按研究方向分二级目录 |
| `Reflection` | `/notes/` | 感悟与判断，允许没依据 |
| `Hypothesis` | `/hypotheses/` | 可检验猜想 |
| `Experiment` | `/experiments/` | 单次实验记录 |
| `Finding` | `/findings/` | 被实验验证的结论 |
| `Problem` | `/problems/` | 问题台账 |
| `Convention` | 根 / `/meta/` | 规则本身 |
| `Glossary` | 根 | 术语表 |
| `CodeMap` | `/meta/` | 代码目录与页面的映射 |
| `Protocol` | `/meta/` | 评测协议 |
| `Template` | `/meta/templates/` | 页面模板 |

## 论文方向（注册制）

`/papers/` 下按研究方向分二级目录。方向集合**不写死在本文件**，而是注册在 [`/papers/directions.yaml`](/papers/directions.yaml)：每个方向带 `question`（问的问题）、`admit`（什么该进来）、`reject`（什么不要进来）和 `methods`（对应的方法页）。检查器直接读那个文件，本文件只写规则。

| 规则 | 检查码 |
|---|---|
| 每篇 `type: Paper` 必须落在 `papers/<已注册方向>/`，不能躺在 `papers/` 根 | E20 |
| 每个注册方向必须有 `papers/<方向>/index.md` | E21 |
| 论文页不得写 `also_relevant_to` / `direction` 等方向字段 | E22 |
| 文件名是论文名（小写连字符），不是「作者-年份」 | W7 |

**目录即方向，一篇只在一个文件夹里。** 这是刻意的简化：一篇论文只回答一个问题，能同时塞进两个方向，通常说明这个分类法没分清问题——这时该改的是方向划分，不是给论文加备注。

跨方向的错觉多半来自「同一条结论被多个方向引用」，那属于 `sources` 的交叉引用（方法页、笔记都可以引同一篇），不需要在 `papers/` 里复制一份。

加一篇论文的动作只有一条命令，方向判据和 frontmatter 都由它处理：

```bash
python3 scripts/papers_index.py new gradient "Boosting Adversarial Attacks with Momentum"
```

增加一个方向的完整动作：`directions.yaml` 加一段 → 建目录 → 写 `index.md`（只需一句本方向的定位语，判据由脚本渲染）→ 跑一次 `papers_index.py` 与 `wiki_check.py`。

### 索引表是生成的

`papers/index.md` 与各方向页的表格位于 `<!-- auto:dirs -->`、`<!-- auto:dir -->` 标记之间，由 `python3 scripts/papers_index.py` 按 frontmatter 生成。手改会在下次刷新时被覆盖——所以**不要手改**，也不要在这几个标记之间写自己的话。

## 来源与逐句引用

`sources` 里每条必须有 `resource`（URL、bundle 内路径，或 `repo://` 开头的仓库路径）。给它一个稳定的 `id`，正文就能逐句挂归属：

```yaml
sources:
  - id: dong2018
    resource: https://arxiv.org/abs/1710.06081
    title: Boosting Adversarial Attacks with Momentum
    author: Dong et al.
    last_modified: 2018-03-15T00:00:00+00:00
```

正文里用 Markdown 脚注引用这个 `id`：

```markdown
梯度做 L1 归一化后再累积[^dong2018]。

[^dong2018]: Dong et al., CVPR 2018, Eq.(5)
```

**这是本库最重要的一条格式约定**。有了逐句归属，agent 才能定位到"哪一句话没有出处"，而不是只能判断"整页有没有出处"。混合了多篇论文的页面（比如 TIM 页同时引用 MI-FGSM 作基线），没有这个就没法核对。

代码类来源用 `repo://` 前缀，指到文件甚至函数：

```yaml
  - id: impl
    resource: repo://transferattack/attack/gradient_method/mi_fgsm.py
    title: MI-FGSM 实现
```

## 信任等级

`verified` 的**验证者身份**决定等级，不看数量：

| 等级 | 判定 | 含义 |
|---|---|---|
| unverified | 无 `verified` | 没人核过 |
| machine-confirmed | 只有 `agent/` 或 `process:` | agent 对过公式或代码 |
| human-reviewed | 有 `human:` | 你本人过过 |

注意：`generated.by` 说明"谁写的"，`verified[].by` 说明"谁确认过"。两者刻意分开——agent 写的页面经你确认后，等级升高，但作者记录不变。

## 过期策略

`stale_after` 到期即视为需要重新确认，但**不自动删除**。本库取值：

| 页面类型 | stale_after |
|---|---|
| 方法页 / 模型页 | 6 个月（跟随代码演进） |
| 实验记录 | 不设（历史事实，不会过期） |
| 论文笔记 | 2 年 |
| 感悟 | 1 年 |
| 规则类 | 1 年 |

过期后处理方式：重新核对 → 更新 `generated.at` 并把 `verified` 追加一条；如果结论已不成立，`status: deprecated` 而不是删除。deprecated 的页面保留，用于重现过去的判断，但不再作为当前依据。

## 链接

- Bundle 内链接优先用绝对路径：`[MI-FGSM](/methods/mi-fgsm.md)`。移动文件时不会断。
- 相对路径也可，但只用于同目录。
- 外部链接直接写 URL。
- 不要外链图片（仓库变大且不可审计）。需要图就描述结构。

`index.md` 与 `log.md` 里的链接同样会被检查（E19）。它们不是概念页，但它们是 agent 的入口——入口断链比正文断链更致命。

## 正文结构

不同类型页面的固定段落见 `/meta/templates/`。缺段不影响合法性，但会被 `wiki_check.py` 记为告警——因为缺段通常意味着这页还没写完。

方法页六段里，「已知失效场景」和「与相邻方法的差异」是核心。只写"这个方法做了什么"的页面，检索价值接近于零。
