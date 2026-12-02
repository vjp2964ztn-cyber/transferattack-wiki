# TransferAttack 知识库

一个按 **OKF v0.2**（Open Knowledge Format）组织的技术知识库，主题是对抗迁移攻击（adversarial transferability）。
它同时承载两件事：**方法与论文的可对账记录**，以及**我自己的判断与猜想**。

- 人类入口：本文件
- Agent 入口：[`AGENTS.md`](AGENTS.md)
- 构造与设计决策：[`ARCHITECTURE.md`](ARCHITECTURE.md)
- 全站目录：[`docs/wiki/index.md`](docs/wiki/index.md)
- 格式规范：[`docs/wiki/meta/conventions.md`](docs/wiki/meta/conventions.md)

## 这个库和其他笔记有什么不同

三条硬约束，缺一条就会退化成"写给自己看的笔记"：

1. **每条记录都挂着可核对的对象。** 方法页有 `resource: repo://...` 指向实现文件，论文笔记有 `sources` 指向 arXiv。读的时候能去核，不只能信。
2. **可信度不由作者声明，由验证者身份决定。** `generated.by` 记"谁写的"，`verified[].by` 记"谁确认过"。两件事分开存。
3. **判断与事实物理隔离。** `notes/` 允许错，`findings/` 只收有实验支撑的结论。中间隔着 `hypotheses/` 和 `experiments/`，不能跳级。

## 30 秒上手

```bash
python3 scripts/wiki_check.py     # 看当前健康度
```

无第三方依赖，Python 3.9+ 即可（开发环境 3.13）。输出长这样：

```
概念文档 50（另 19 个保留文件）
方法覆盖      full 0 / partial 4 / stub 26
论文方向      gradient 1
信任等级      human 0 / machine 7 / unverified 43
open 问题     2  (high 1 / medium 1)
结论：通过（1 警）
```

`结论：通过` 之后才适合提交。非 0 退出码表示有 `E` 级问题，含义见 [`ARCHITECTURE.md`](ARCHITECTURE.md) 的「检查码全表」一节。

## 四种日常操作

### 1. 记一篇读过的论文

```bash
python3 scripts/papers_index.py new gradient "Boosting Adversarial Attacks with Momentum"
```

会在 `docs/wiki/papers/gradient/boosting-adversarial-attacks-with-momentum.md` 生成一页，frontmatter 与六段骨架都已填好。你只需要补：

| 段落 | 写什么 |
|---|---|
| 一句话 | 这篇改了什么、凭什么有效 |
| 做法 | 关键公式，以及和基线差在哪一步 |
| 我读到哪 | 读完全文 / 只读了方法 / 只看了摘要（这条决定后面判断的可信度） |
| 没读懂的地方 | 写具体：哪个公式、哪步推导、哪个实验设置 |
| 我的判断 | 允许主观，但标题要是可反驳的论断 |
| 会怎么用 | 和本库哪个方法页、哪个猜想有关 |

**方向怎么选**：读 [`docs/wiki/papers/directions.yaml`](docs/wiki/papers/directions.yaml)，每个方向有 `question`（问什么问题）、`admit`（什么该进来）、`reject`（什么不该进来）。选不出来通常说明问题本身没收敛，先想清是问"怎么做"还是"为什么"。

**文件名就是论文名**（小写连字符），不要写成 `dong-2018-momentum`——那是作者年份，不是论文名。

### 2. 写一条感悟

复制 [`meta/templates/reflection.md`](docs/wiki/meta/templates/reflection.md) 到 `docs/wiki/notes/`。

- 标题写成**可反驳的论断**：「MI-FGSM 在 ViT 上的增益主要来自 DIM」好过「关于 ViT 的一些想法」
- 必须填「什么会推翻它」。填不出来说明这是情绪不是判断，先别收
- **不加 `verified` 字段**。加了之后 agent 会把"你觉得"当成"已确认"，整个检索质量会塌

### 3. 把感悟升级成猜想

复制 [`meta/templates/hypothesis.md`](docs/wiki/meta/templates/hypothesis.md) 到 `docs/wiki/hypotheses/`，命名 `H-0001-<slug>.md`。三条必须全满足，缺一条退回 `notes/`：

1. **可判定**：条件 + 预期 + 对比对象
2. **可执行**：写得出命令，或至少写得出改哪个文件、跑哪几组
3. **有"无法判断"这一档**：没有它，任何结果都会被解释成支持猜想

现成的例子：[`H-0001`](docs/wiki/hypotheses/H-0001-dim-confound.md)（四格对照，判断动量项对 ViT 迁移率的独立贡献）。

### 4. 补一个方法页

复制 [`meta/templates/method.md`](docs/wiki/meta/templates/method.md) 到 `docs/wiki/methods/<方法>.md`，六段按顺序填。两个要点：

- 把 `coverage` 从 `stub` 改成 `partial`——在此之前这页不许被引用
- 核对 `resource` 指向的文件真实存在，参数默认值与代码一致（这是本库最高频的问题来源）

六段里 **「已知失效场景」和「与相邻方法的差异」** 是核心。只写"这个方法做了什么"的页面检索价值接近于零。

## 命令

```bash
python3 scripts/wiki_check.py                # 全量检查
python3 scripts/wiki_check.py --json         # 机读，供自动化
python3 scripts/papers_index.py              # 刷新论文索引表
python3 scripts/papers_index.py --check      # 只比对，过期返回非 0
python3 scripts/papers_index.py new <方向> "<论文标题>"
python3 scripts/gen_stubs.py --dry-run       # 看会补哪些占位页
```

`papers_index.py --check` 适合挂进 CI 或定时任务：有人手加了论文页却没刷索引，这一步会发现。

## 目录在哪

```
docs/wiki/                 ← OKF bundle 根
├── index.md               全站地图
├── log.md                 变更历史
├── scope.md glossary.md   边界与术语
├── meta/                  规则、代码地图、评测口径、7 个模板
├── methods/               30 个方法页（4 正文 + 26 占位）
├── models/                4 个模型页
├── papers/                按方向分 7 个二级目录
├── notes/                 感悟
├── hypotheses/            猜想
├── experiments/           实验记录（当前为空）
├── findings/              结论（当前为空）
└── problems/              问题台账
scripts/                   检查器与索引生成器
```

完整构造与每层为什么这样分，见 [`ARCHITECTURE.md`](ARCHITECTURE.md)。

## 不要做的事

| 禁止 | 原因 |
|---|---|
| 手改 `<!-- auto:dirs -->` / `<!-- auto:dir -->` 之间的表格 | 下次刷新会被覆盖，且你改的和文件实际位置会不一致，agent 会导航到错的地方 |
| 一篇论文在两个方向目录各放一份 | 两份必然不同步，agent 无法判断哪个新，比缺这一页更糟 |
| 直接往 `findings/` 写结论 | 那一层只接受有实验记录支撑、且人确认过的内容 |
| 在 `notes/` 里加 `verified` | 会让"判断"伪装成"已确认" |
| 发现问题直接改掉原文使其自洽 | 下一个人就再也发现不了了。正确做法：写 `problems/P-xxxx`，原文只降 `status` |

## 当前状态（2026-12-02）

| 项 | 值 |
|---|---|
| 概念文档 | 50（另 19 个保留文件） |
| 方法覆盖 | full 0 / partial 4 / stub 26 |
| 论文 | 1 篇，7 个方向中 `gradient/` 有内容 |
| 信任等级 | human 0 / machine 7 / unverified 43 |
| 问题 | open 2（P-0002 high：`resource` 路径未在真实仓库核对） |

`human 0` 是最该改的数字：目前没有一页经过本人确认。在任意页的 `verified` 里加一条 `human:<你的标识>`，该页等级立刻升为 human-reviewed。

## 怎么合并进 TransferAttack 仓库

本库设计成可作为子目录存在，`docs/wiki/` 就是 bundle 根，站内链接以 bundle 根为基准，所以直接拷贝即可：

```bash
cp -r AGENTS.md README.md ARCHITECTURE.md docs/wiki scripts <目标仓库>/
cd <目标仓库>
python3 scripts/wiki_check.py     # 会出现一批 resource 路径不存在的错误
```

这批错误是正常的，也是**必须处理的第一步**：`resource: repo://...` 里的路径按上游常见布局推断，没在真实目录树验证过（已记为 P-0002）。逐条改对之后，"文档 ↔ 代码"对账链路才真正打通。
