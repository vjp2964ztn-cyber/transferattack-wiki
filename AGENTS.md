# AGENTS.md — 本仓库知识库的操作手册

> 面向 AI agent。人类读者从 [`README.md`](README.md) 开始，构造与设计决策见 [`ARCHITECTURE.md`](ARCHITECTURE.md)，全站目录见 [`docs/wiki/index.md`](docs/wiki/index.md)。

## 0. 这个库是什么

`docs/wiki/` 是一个 OKF v0.2 知识 bundle，记录 TransferAttack 的方法、模型、论文阅读、感悟与实验结论。

它不是文档站，是**可对账的知识**：每条记录都挂着 `resource`（代码路径）、`sources`（论文），以及 `verified`（谁核过）。格式约定见 [`docs/wiki/meta/conventions.md`](docs/wiki/meta/conventions.md)。

## 1. 你的两个任务

| 任务 | 触发 | 产出 |
|---|---|---|
| **检索 retrieval** | 有人问迁移攻击的问题 | 带出处与信任等级的答案 |
| **巡检 sweep** | 定时或被要求检查库的健康度 | `problems/` 下的新条目 |

## 2. 检索顺序

不要全库扫描。按渐进式披露逐层收敛：

1. 读 `docs/wiki/index.md` → 找到目标子目录的 `index.md`。
2. 读该目录的 `index.md` → 定位候选页面（每个 index 都有 `coverage` 列）。
3. 看 frontmatter 过滤：
   - `coverage: stub` → **不得作为依据**，只能回答"此处待补"。
   - `status: deprecated` → 不得作为当前结论。
   - 信任等级从 `verified` 推断（见下）。
4. 读正文。遇到 `resource:` 指向的实现，**去读代码**，不要只信描述。
5. 需要论文依据时，顺着脚注 `[^id]` 找到 `sources[].id` 的 `resource`。

### 论文层多一层收敛

问题涉及"论文怎么说"时，不要直接扫 `/papers/`，先选方向：

1. 读 [`papers/directions.yaml`](docs/wiki/papers/directions.yaml)，按每个方向的 `question` 判断问题属于哪一个；
2. 进 `papers/<方向>/index.md`，看该方向的表格；
3. 方向由目录唯一决定，论文页里没有方向字段。同一篇论文被方法页、笔记多处引用是正常的，走 `sources` 交叉引用，不在 `/papers/` 里复制两份。

**方向选不出来，说明问题本身还没收敛**——先问清是问怎么做（方法）、问为什么（机理）还是问算不算数（评测），再检索。硬扫全目录会拿到一堆方向不对的笔记，然后把它们的判断当成同一类证据用。

### 信任等级

| 等级 | 判定 | 引用时必须怎么说 |
|---|---|---|
| human-reviewed | `verified` 里有 `human:` | 可直接引用 |
| machine-confirmed | `verified` 只有 `agent/` 或 `process:` | "库内记录如此，agent 已核对公式 / 代码" |
| unverified | 无 `verified` | "未核，仅线索" |

**永远不要**用 `generated.by` 判断可信度——它只说明谁写的。

### 引用格式

每个结论后标注页面路径与信任等级：

```
MI-FGSM 的代价是 T 大时方向惯性过强（docs/wiki/methods/mi-fgsm.md，machine-confirmed）
```

`/notes/` 下的内容一律标注："这是笔记里的判断，非结论"。`/papers/` 下的「我的判断」同理。

## 3. 什么算"问题"

必须同时满足三条：

1. **可指认**——能指到文件、行号、具体数字；
2. **有证据**——引用了代码片段、论文位置或实验输出；
3. **有影响**——会让复现、结论或使用方式出错。

类型：`P-CONFLICT` `P-UNSOURCED` `P-GAP` `P-STALE` `P-BROKEN` `P-AMBIG` `P-RISK`（判据见 [`problems/index.md`](docs/wiki/problems/index.md)）。

**不算问题**：措辞偏好、排版、你没读懂、"建议补充更多内容"。

## 4. 落账方式

- 新问题 → `docs/wiki/problems/P-<四位>-<slug>.md`，编号取现有最大值 +1，**一次性占用不复用**。
- 已有结论被推翻 → **不要改结论**。写问题页，存证，然后：
  - 把原页 `status` 降为 `draft`（表示"未确认"）；
  - 在问题页 `relates_to` 回链该页。
- 问题真正解决 → `problem_state: fixed` + 必填 `resolution`，写清**怎么验证的**（跑了什么、对比了什么）。只写"已修复"不合格。

## 5. 巡检怎么跑

先机械，后语义。

```bash
python3 scripts/wiki_check.py            # 人读
python3 scripts/wiki_check.py --json     # 机读，用于自动化
python3 scripts/papers_index.py          # 刷新 /papers/ 索引表
python3 scripts/papers_index.py --check  # 只比对索引是否过期
```

机械检查覆盖：frontmatter 合法性、Actor 与时间格式、来源条目、脚注归属、断链（含 `index.md` / `log.md`）、`relates_to` 悬空、`resource` 路径、问题编号重复、论文层（路径必须在 `papers/<方向>/`、方向页存在、不得带方向字段、文件名须是论文名）。

索引表过期时 `papers_index.py --check` 返回非 0，可挂进巡检：有人手加了论文页但没刷索引，这一步会发现。

机械通过后按下列清单做语义巡检：

| 检查项 | 做法 | 类型 |
|---|---|---|
| 文档写的默认参数 vs 代码默认值 | 打开 `resource:` 指向的函数签名逐项比对 | P-CONFLICT |
| 页面里的性能数字 vs 论文表格 | 逐行比对，不一致即记 | P-CONFLICT |
| 数字没有具体出处 | 查脚注是否指到表号 / 页码 | P-UNSOURCED |
| 方法页 `resource` 指向的实现不存在 | 查 `/meta/codebase-map.md` | P-STALE |
| 结论没写实验设置（ε / T / 数据集 / 受害模型） | 检查字段完整性 | P-AMBIG |
| 同一事实在两个页面有不同版本 | 顺 `relates_to` 与反向链接交叉比对 | P-CONFLICT |
| 实验记录缺基线或缺随机种子 | 对照 `/meta/templates/experiment.md` | P-GAP / P-RISK |
| 感悟里「什么会推翻它」写得出来但没建假设 | 读 `/notes/` | P-GAP |
| 假设悬着超过 3 个月无进展 | 看 `generated.at` | P-GAP |

一次巡检**最多提交 10 条**，按 severity 排序。宁少勿滥——低价值问题会淹没真问题。

## 6. 你可以主动做的事

除了记录问题，你可以在 `/hypotheses/` 新建假设——但必须满足：

1. 命题可判定（条件 + 预期 + 对比对象）；
2. 验证可执行（写得出命令，或至少写得出改哪个文件、跑哪几组）；
3. 判定标准包含"无法判断"这一档。

三条缺一，退回 `/notes/` 当感悟记。

**不要**直接往 `/findings/` 写结论——那一层只接受有实验记录支撑的、由人确认过的内容。

## 7. 禁止

- 编造论文标题、作者、arXiv 号、性能数字。不确定就把字段留空并记 `P-UNSOURCED`。
- 用"领域常识"填补空白。
- 静默修改已有结论使其自洽——那会让下一个人失去发现问题的机会。
- 把 `/notes/` 的判断表述成结论。
- 为凑数量提交低价值问题。

## 8. 输出格式

巡检结束：

```
巡检范围: <commit sha 或日期>
机械检查: N 项通过 / M 项告警
新增问题: P-00xx (severity) — 一句话
覆盖率:   stub 26/30 → 23/30
信任等级: human 0 / machine 7 / unverified 43
建议下一步: ...
```
