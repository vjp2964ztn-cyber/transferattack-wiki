# 架构说明

本文件写**构造与设计决策**：每层为什么这样分、每个字段为什么存在、哪些方案被否决过以及原因。
格式细节见 [`docs/wiki/meta/conventions.md`](docs/wiki/meta/conventions.md)，日常操作见 [`README.md`](README.md)，agent 规程见 [`AGENTS.md`](AGENTS.md)。

## 一、分层依据：能不能当依据

目录不按主题切，按**可信度**切。同一个"ViT 迁移性"话题，素材可能分散在四处，它们的可信度完全不同：

```
事实层  methods/ models/        有 resource 可核对，错了能查出来
论文层  papers/                 有 sources 可追溯，是证据而非结论
判断层  notes/ hypotheses/      允许错，但必须标出来、必须可被推翻
验证层  experiments/ findings/  有实验支撑，且写清边界
```

再加两条横切：`meta/` 存规则（约定、代码地图、评测口径、模板），`problems/` 存问题台账。

**为什么不用"方法/模型/优化/评估"这种主题分层？** 主题分层无法回答"这条能不能信"，而 agent 检索时最需要的恰是这个。同一目录下 `fgsm.md`（有正文）和 `dim.md`（占位）在主题上等价，在可信度上不等价——分层必须让这个差异在路径上就可见。

**为什么判断层要单独存在？** 感悟如果不收，思考就流失；如果混进事实层，agent 会把"你觉得"当"已确认"。唯一解法是物理隔开 + 强制标注，而不是靠 agent 自觉。

## 二、单页构造

```yaml
---
type: AttackMethod                # 必填，唯一规范强制字段
title: MI-FGSM
description: 一句话说清它改了什么   # agent 判断是否打开全文的唯一依据
resource: repo://transferattack/attack/gradient_method/mi_fgsm.py
tags: [gradient-based, momentum]
coverage: partial                 # stub | partial | full（本库扩展）
generated: { by: workbuddy/agent, at: 2026-12-02T11:05:00+08:00 }
verified:  [{ by: workbuddy/agent, at: 2026-12-02T11:05:00+08:00 }]
status: draft                     # draft | stable | deprecated
stale_after: 2027-06-02T00:00:00+08:00
---
```

方法页正文六段：一句话 / 做法 / 关键参数 / 迁移性证据 / **已知失效场景** / **与相邻方法的差异**。

### 几个字段的取舍

| 字段 | 为什么不能省 |
|---|---|
| `resource` | 有它才能"读代码而不是读描述"。方法文档与代码默认值不一致，是这类仓库最高频的真问题 |
| `coverage` | OKF 的 `status` 表达不了"内容完整度"。26 个占位页靠它免于被当结论引用 |
| `sources[].id` + 正文 `[^id]` | 精确到**哪一句话**没出处。整页挂出处时，混引多篇的页面无法核对 |
| `stale_after` | 代码一重构，方法页自动进待确认队列，而不是悄悄变成错的 |
| `verified[].by` | 信任等级由**验证者身份**推导，不看数量。谁写的 ≠ 谁确认过的 |

所有时间戳必须带时区。不带时区的时间跨机器比较会算错，而且错得很安静。

## 三、两条链路

**检索链路**（有人提问）

```
index.md → 子目录 index.md → frontmatter 过滤（coverage / status / verified）
        → 正文 → resource 指向的代码 / sources 指向的论文
```

关键是**渐进式披露**：每个目录都有 `index.md`，agent 逐层收敛，不必把 50 个文件塞进上下文。这也是 `index.md` / `log.md` 被定为保留名的原因——它们是导航枢纽，不是概念页。

**巡检链路**（定期体检）

```
wiki_check.py（机械：格式、链接、路径、编号）
      ↓ 通过
语义比对（文档参数 vs 代码签名 / 页面数字 vs 论文表格 / 跨页同一事实）
      ↓
problems/P-xxxx 落账，原文只降 status，不改结论
```

### 为什么禁止静默修复

发现问题直接改原文使其自洽，是看起来最负责、实际最有害的做法：矛盾被抹平成自洽的假知识，下一个人再也发现不了。所以规矩是**只落账不改结论**——原文 `status` 降为 `draft`，问题页用 `relates_to` 回链。

## 四、问题台账

`type: Problem` 在 OKF 之上加三个字段，因为 `status` 表达不了"处理到哪一步"：

```yaml
problem_type: P-CONFLICT   # P-CONFLICT|P-UNSOURCED|P-GAP|P-STALE|P-BROKEN|P-AMBIG|P-RISK
problem_state: open        # open|confirmed|fixed|wontfix
severity: high             # high|medium|low
resolution: <怎么验证的>    # fixed 时必填
```

编号 `P-0001` 一次性占用不复用。`fixed` 必须写清**怎么验证的**（跑了什么、对比了什么），只写"已修复"不合格。

一个条目要成立，必须同时满足：可指认（能指到文件/行号/数字）、有证据（引用代码或论文位置）、有影响（会让复现或结论出错）。措辞偏好、排版、"建议补充更多内容"都不算。

## 五、论文层：目录即方向

```
papers/
├── directions.yaml    ← 方向注册表，唯一事实来源
├── index.md           ← 方向表（自动生成）
├── gradient/          梯度与更新规则
├── transform/         输入变换与数据增强
├── objective/         目标函数与损失设计
├── model/             代理模型与集成
├── generation/        生成式攻击
├── mechanism/         迁移性机理
└── evaluation/        评测与综述
```

划分依据是**攻击流程的哪个环节被改动了**，不是技术流派。好处是每个方向都能对上一组代码目录（`gradient/` ↔ `gradient_method/`，`transform/` ↔ `input_transformation/`），agent 能从论文直接跳到实现。

`directions.yaml` 每个方向四项：`question`（问什么问题）、`admit`（什么该进来）、`reject`（什么不要进来）、`methods`（对应方法页）。

**`reject` 比 `admit` 重要。** 没有边界的分类法，最后所有东西都会挤进第一个维度。

### 被否决的方案

早期版本给论文加过 `also_relevant_to: [transform, evaluation]` 字段来表达"一篇论文跨两个方向"。已删除，理由：

- 一篇论文只回答一个问题。硬要挂两个方向，通常说明**方向划分本身没分清问题**——那时该改的是划分，不是给论文加备注
- 同一篇论文被方法页、笔记多处引用是正常的，那属于 `sources` 交叉引用，不需要在 `papers/` 里复制

同理，`inbox/`（待归类）也被删了：它与"每篇必须有方向"自相矛盾，且"待归类"桶最终会变成第二个根目录。

### 索引表是生成的

`papers/index.md` 与各方向页的表格位于 `<!-- auto:dirs -->` / `<!-- auto:dir -->` 标记之间，由 `scripts/papers_index.py` 按 frontmatter 渲染。手改会被下次刷新覆盖。

这么做不是为了省事，是为了**消除两处不一致**：方向表与文件实际位置一旦不同步，agent 会导航到错的地方，而且不报错——只会静默返回错内容。

## 六、检查码全表

`E` 级阻塞（exit 1），`W` 级提示。

| 码 | 检查内容 |
|---|---|
| E1 | `index.md` / `log.md` 是保留名，不得带 `type` |
| E2 | 缺少 frontmatter |
| E3 | 缺少必填字段 `type` |
| E4 | `status` 非法 |
| E5 | `coverage` 非法 |
| E6 | `generated` 缺失，或缺 `by` / `at` |
| E7 | Actor 格式非法（应 `human:x` / `name/model` / `process:x`） |
| E8 | 时间不是 ISO 8601 带时区 |
| E9 | `verified` 条目不是 `{by, at}` 映射 |
| E10 | `sources` 条目缺 `resource` |
| E11 | 正文脚注 `[^id]` 在 `sources` 里没有对应条目 |
| E12 | `relates_to` 指向不存在的文件 |
| E13 | 概念页正文断链 |
| E14 | `resource` 指向的仓库路径不存在 |
| E15 | 问题页路径不合 `problems/P-xxxx-<slug>.md` |
| E16 | `problem_type` / `problem_state` / `severity` 取值非法 |
| E17 | `problem_state: fixed` 但缺 `resolution` |
| E18 | 问题编号重复 |
| E19 | `index.md` / `log.md` 断链（入口断链比正文断链更致命） |
| E20 | 论文页不在 `papers/<已注册方向>/` 下 |
| E21 | 注册方向缺目录或缺 `index.md` |
| E22 | 论文页写了方向字段（方向由目录唯一决定） |
| W1 | `type` 不在本库词表内 |
| W2 | 已过 `stale_after` |
| W3 | `coverage` 非 stub 但缺正文段 |
| W4 | 孤儿页（没有任何页面链接到它） |
| W5 | `stub` 占比超过 50% |
| W7 | 论文文件名不是论文名（如「作者-年份」式） |

检查器自带一个缩进感知的 YAML 子集解析器，不依赖 PyYAML——本库要在别人机器上直接可跑，少一个安装步骤就少一次放弃。

## 七、新增东西的动作

**加一个论文方向**

1. `docs/wiki/papers/directions.yaml` 加一段（写好 `reject`）
2. 建 `docs/wiki/papers/<id>/`，写 `index.md`（一句定位语即可，判据由脚本渲染）
3. `python3 scripts/papers_index.py` 刷新
4. `python3 scripts/wiki_check.py` 确认 E21 不再触发

**加一个 `type`**

先在 `conventions.md` 的 type 词表登记，否则报 W1。新增类型必须同时说明：放哪个目录、正文固定哪几段、`stale_after` 取多久。

**加一个检查规则**

写进 `scripts/wiki_check.py` 后，**必须注入一个违规样例验证它真的会触发**，再删掉样例。没验证过的规则等于没写。

## 八、已知局限

| 局限 | 现状 | 缓解 |
|---|---|---|
| `resource` 路径未经真实仓库核对 | P-0002（high），`codebase-map.md` 全部未勾选 | 合并进仓库后立即跑检查器，逐条修正 |
| 方法层内容稀疏 | 30 个方法里 26 个是占位 | P-0001（medium），优先补出现在最多页面「差异」段的那些 |
| 验证层从未运转 | `experiments/` 与 `findings/` 为空 | 唯一路径是先解 P-0002，H-0001 才能开跑 |
| 无人工确认记录 | `human 0 / machine 7 / unverified 43` | 逐页过一遍，在 `verified` 加 `human:<标识>` |
| 语义巡检依赖模型判断 | 机械检查无论文含义的理解 | AGENTS.md 第 5 节给了清单，但要人复核 |

前三条不是设计缺陷，是**空库的正常状态**——骨架先立，内容后填。真正需要警惕的是第四条：一个库如果永远没有 `human:` 记录，它就是在用 agent 的自我核对冒充人工确认。
