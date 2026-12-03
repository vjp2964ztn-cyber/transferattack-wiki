# 变更历史

按日期倒序。`@` 后为操作者，与 frontmatter 里 `generated.by` / `verified[].by` 使用同一套 Actor 约定。

## 2026-12-03

* @workbuddy/agent 修 `wiki.py` 的两处 `by=None`：`ingest` 不传 `--by` 时，spec 与速览骨架的 `generated.by` 会写成字符串 `None`，投喂日志也会写成 `@None`。根因是 `scaffold_specs` / `scaffold_digest` 收到显式 None 覆盖了函数默认值，现统一兜底为 `workbuddy/agent`，`digest.scaffold` 也加了同名默认。
* @workbuddy/agent 投喂论文 [Disrupting Semantic and Abstract Features for Better Adversarial Transferability](adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/index.md)（SAFER，MM '25）。归 `advanced-objective` 而非 `input-transformation-based`：BlockMix 与 Self-Mix 只用于估 FIA 式权重矩阵，不参与梯度平均，真正改变的是 `L=Σ(Δ⊙f_k)` 里的 Δ；把变换改成 DIM 那种用法即退化为另一篇论文。这是该方向第一篇，方向 spec 的空缺由此填补。速览记了三个可核的问题：正文称对 NAA 平均领先 3.1%，按 Table 1 七个黑箱相减为 3.4%；Table 1 与 Table 5 的 MIM 基线不同（VGG-16 39.6 对 38.9）；Algorithm 1 中 μ 同时指 MIM 衰减因子与 Self-Mix 混合强度。摘要与 64 条参考文献已译，附录 25 张整页碎片按归档顺序列出、不臆造图号。
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 目标层](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 集成次数](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 混合强度](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · SAFER](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 频谱自混合](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 块混合](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 高频成分](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 抽象特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 语义特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 权重矩阵](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 特征级攻击](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Disrupting Semantic and Abstract Features for Better Adversarial Transferability](adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/index.md)
* @workbuddy/agent `wiki_check.py` 新增第五层 `translation`，把漏译本从「要人记得跑」改成「默认报错」。此前 `wiki_check.py` 只扫 `wiki/`，`translation_check.py` 又是独立命令，投喂只做提取不产译文时整条链路全绿——SID 与 LI-Boost 就是这样漏的。现按论文逐篇核对：缺整个目录只报一条（不再逐章刷屏）、缺章节与多出章节各报一条、总目录对每篇重复校验后归并到 `human/zh-CN/index.md` 报一次、页码与图片链接缺失照旧报。实测三场景：全绿 0 错误、缺目录 2 错误（总目录断链 + 缺目录）、缺单章 2 错误（缺页 + 首页断链），还原后回到 0。`translation_check.py` 保留独立入口，逻辑改为调用同一函数，不再有两份实现。
* @workbuddy/agent 把 `paper-read` 从 `.workbuddy/reference/`（本地参考，不入库）移入 `skills/paper-read/`，与 `anti-defensive-writing` 并列。`AGENTS.md` 规定其唯一用途是对照 PDF 原文拆解：通读用 `read` 档、判断结论是否站得住用 `deep` 档，`skim` 档不得写入速览；产出英文分析，落库仍按六节写中文。禁令同时收紧——回答「库里某页写了什么」不得用它的分析顶替既有页面，否则等于绕过证据链把原文重读一遍。上游 agents/ 的自动激活配置未带入，避免它在读库场景被触发。
* @process:codex 将 `anti-defensive-writing` 放入与 `wiki/` 同级的 `skills/`，并在 `AGENTS.md` 规定技能仅用于对照原文拆解论文及撰写入库内容。
* @workbuddy/agent 补齐两篇缺失的中文译本：[SID](adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) 与 [LI-Boost](adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md)，各 8–9 个章节，均通过 `translation_check.py`。此前投喂只做了原文与速览，漏了 AGENTS.md 第 66–70 行要求的译本步骤，而 `wiki_check.py` 只扫 `wiki/`、`translation_check.py` 又只在手动指定论文时执行，缺译本不会报错——这是静默缺口。
* @workbuddy/agent 记录一处结构性妥协：LI-Boost 的 `experiment.md` 与 `appendix.md` 因 PDF 整页位图，抽取产物是 93 个位图碎片而非独立插图，无法按图号逐张对应。译文在这两页末尾按归档顺序列出全部碎片（标注「位图碎片」），以满足 `translation_check.py` 的图片可回看要求，同时不臆造图号。正文表格同样不转录数值，只保留表注并注明须回看原页。
* @process:codex 从 NI-FGSM／SIM 原文补录 27 个术语与写作搭配，补齐现有词条的原文位置。[Gradient-based 术语表](adversarial-examples/gradient-based/glossary.md)
* @process:codex 将写作用语登记纳入 agent 的论文归档、重抽和阅读流程。投喂与重抽输出本方向术语表、原文页码链接示例及校验命令。[收录判据](adversarial-examples/glossary.md#收录判据)
* @workbuddy/agent 修 `paper_pdf.py` 的解压上限：pypdf 7 默认把单条流的解压输出限制在 75 MB，TIFS 这类把整页做成位图的论文会报「Limit reached while decompressing」并中止投喂，且中止时已在 `assets/` 留下 51 个半成品文件。现放宽到 400 MB，仍是防御性上限。
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 局部不变性](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · LI-Boost](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Boosting the Local Invariance for Better Adversarial Transferability](adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md)：按方向 R4 归 `input-transformation-based`——平移邻域内的变换发生在每次迭代，且变换本身是主改动。本篇与同方向 SID 的关键差异是自带 300 次等算力对照（MI 加到 300 迭代反而下降），SID 没有。提取缺陷已记入论文层 spec：Table II/III 跨页被切到 `method.md`。
* @human:Lianxu 确认全库 41 份 `spec.md`：`status` 由 `draft` 升 `stable`，写入 `confirmed.by: human:Lianxu`。此前 41 份均由 `workbuddy/agent` 起草且未经人核——宪法约束的是 agent 自身，agent 起草兼确认等于自判，所以确认动作由人完成，`spec.py --confirm` 对非 `human:` 前缀直接拒绝（退出码 2）。
* @workbuddy/agent 新增论文速览页 `digest.md` 与 `Digest` 类型：六节固定为「一句话 / 设定 / 方法 / 结果 / 局限 / 待核」，由 `schema/entities.yaml` 按字面强制，缺一节校验即失败。三篇论文的速览已填（[MI-FGSM](adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/digest.md)、[NI-FGSM](adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/digest.md)、[SID](adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/digest.md)），均在论文首页「速览」组置顶。
* @workbuddy/agent 新增 `wiki/scripts/digest.py`：`scaffold` 按 `extraction.json` 生成骨架（章节、页码、图表数由脚本数，判断留空）、`check` 报 TODO 与空单元格、`prompt` 输出填写指令。`wiki.py ingest` 现在同时自动补 `spec.md` 与速览骨架——此前每投喂一次都会在论文首页留一个 `spec.md` 断链。
* @workbuddy/agent 为 SID 补齐论文层与 `assets/` 两份 `spec.md`：`ingest` 不自动生成它们，缺了会让索引顶部的 `spec.md` 链接断掉。核对参考文献后有两处与常见写法不同——SIA 是 Structure Invariant Attack，非 Smooth Input；SSA 在本文引的是 [19]「Frequency domain model augmentation」，全称标为待核，术语表按此登记。
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · BSR](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · SSA](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · SIA](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · SID](adversarial-examples/input-transformation-based/glossary.md)
* 投喂论文 [Leveraging Spatial Invariance to Boost Adversarial Transferability](adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md)
* @workbuddy/agent 补上术语增量：投喂流程此前完全不碰 glossary，`wiki.py` 里没有一处相关代码。六份方向术语表由散文小节改为四列表（术语 / 统一叫法 / 不要写成 / 出处）并补齐 `generated`、`status`、`stale_after`；领域表新增[收录判据](adversarial-examples/glossary.md)，写明跨方向词与本方向词的准入差异。新增 `wiki/scripts/glossary.py`：`add` 查重后追加到表尾并只改 `generated.at` 一行（不重排 frontmatter）、记 log；`check` 校验列数与重复条目，并按「出处」列找出本方向尚未覆盖的论文。`wiki.py ingest` 结束时打印三层表都没有的缩写候选，不自动写入。
* @workbuddy/agent 宪法补两条、修正一处编号归属：`R9` 升为根定义——证据、定位、边界三项齐全才升 `stable`，下层只写本层三项是什么；`R10` 新增「入站与索引」——`index.md` 全是 `wiki.py index` 的生成物，进索引无需审批，门槛因此必须卡在**建页**（一手对象 / 可推翻判断 / 结构性页面三者之一），退出用 `status: deprecated` 原位降级、不搬 `archive/`。六份 `papers/spec.md` 的 `R9` 统一改称「完成度」并回链根定义；`R5.5` 的 `stub` 更正为 `coverage: stub`。
* @workbuddy/agent 重写 39 份 spec 的正文：根宪法改为**槽位制编号**（同一编号全库同义，`R9「完成度」`由 `<方向>/papers/spec.md` 引入），六个方向补上各自的归属边界与三类「不算本方向证据」，论文层补上按方向的必录设置，两篇已收录论文补上本篇的定位陷阱。此前的 26 份规则由模板批量生成，六方向同文，尚无判断力。
* 确认状态成为可查事实：`spec.py --confirm <path> --by human:<标识>` 写入 `confirmed` 并升 `stable`；`spec` 层新增两条校验——`status` 只能是 `draft`/`stable`，`stable` 必须带 `human:` 确认记录。`spec.py` 不再生成规则正文，只保留 `--check`/`--status`/`--confirm`/`--scaffold`。
* @workbuddy/agent 加入分层宪法：每个目录一份 `spec.md`，由外向内继承，根为 [知识库宪法](spec.md)。`spec.md` 与 `index.md`、`log.md` 同属保留文件名，不作为导航条目；各层 `index.md` 顶部增加一行指向本层 spec。
* 校验器新增 `spec` 层（`--layer spec`），检查继承链是否抵达根宪法、`extends` 是否成环、`overrides` 引用的编号是否存在、覆盖是否写了理由、编号是否重复、`review_after` 是否过期、是否缺禁止段。新增 `wiki/scripts/spec.py`，为缺少 spec 的目录生成骨架。
* 修正两处 Windows 兼容问题：`wiki.py` 的写入锁在无 `fcntl` 平台改用 `msvcrt`，锁文件移出 bundle；图表比对由逐字节改为像素级，避免 PNG 编码差异被误报为图片损坏。

## 2026-12-02

* @process:codex 归档 [Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks](adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/index.md) 的 ICLR 2020 论文（arXiv v5），补齐简体中文译本，记录 [P-0003](adversarial-examples/thoughts/problems/P-0003-ni-fgsm-paper-parameters.md) 的参数差异。
* 为供人阅读的中文译本加入投喂提示词、公共模板和独立校验，译本入口位于仓库 README。
* 投喂开始从 PDF 提取章节原文和图表。新增独立校验，重读原始 PDF 核对原文区块和生成图片。
* 补充索引与页面描述，将跨方向研究资料并入领域 `thoughts/`，为笔记、假设和问题增加模板。
* Wiki 首页增加按领域分组的论文 `type` 导航，直达论文与思考索引。
* 将共用 schema 和操作脚本移入 Wiki bundle。
* 清理重复的范围说明、已关闭的旧方法目录覆盖率记录，以及未用于现有论文和思考流程的实验模板。
* 思考模板增加优点、缺点、不足与边界、新颖性和改进方向，按当前问题选用。
* 论文目录增加 `assets/`，各子方向改用 `thoughts/` 存放用户和 agent 的个人思考。
* 论文改用原始 PDF 与按章读取的目录，章节通过 `related` 互链。迁移了 MI-FGSM 的 arXiv 原文与章节定位。
* 投喂论文 [Boosting Adversarial Attacks with Momentum](adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/index.md)
* 为六个子方向各加一份论文 schema，投喂和巡检按论文所在方向校验。
* 论文页用 `type` 记录所属子方向，生成器和校验器据此核对论文分类。
* 用 frontmatter 的 `related` 记录概念之间的关系。公共阅读约定位于 bundle 根，跨方向研究记录归入 `research/`。
* 重建为按领域和子方向组织的 OKF 0.2 论文知识库。迁移论文、实体及研究记录，并增加投喂、模板生成和分层校验。

- @human:owner 评审意见：加模板、按方向分文件夹、文件夹里按论文名区分、论文不再标方向。@workbuddy/agent 据此改造论文层——删除 `also_relevant_to`（目录即方向，E22 拒绝该字段）、删除 `inbox/`、文件名改为论文名（`dong-2018-momentum.md` → `boosting-adversarial-attacks-with-momentum.md`，W7 拦「作者-年份」式命名）、`papers_index.py` 新增 `new` 子命令按模板生成页面、删除总目录里的全量论文表以去重。
- @workbuddy/agent `/papers/` 改为按研究方向分二级目录，方向集合注册在 `papers/directions.yaml`；新增 `also_relevant_to` 表达跨方向，禁止一稿两份；索引表改由 `scripts/papers_index.py` 生成。检查器新增 E19（保留页断链）、E20（论文路径/未注册方向）、E21（方向缺 index.md）、E22（跨方向字段非法）、W6（inbox 积压）、W7（文件名不合规）。
- @workbuddy/agent 按 OKF v0.2 重建 bundle。frontmatter 从自拟字段迁移到 `generated` / `verified` / `sources` / `stale_after`；每个目录补 `index.md`（渐进式披露）；新增 `/papers/`、`/notes/`、`/hypotheses/` 三棵子树承载论文与感悟。
- @workbuddy/agent 写入方法页 4 篇（FGSM / I-FGSM / MI-FGSM / TIM），模型页 1 篇（ResNet-50），其余为占位页。
- @workbuddy/agent 建立问题台账，开 P-0001（覆盖不足）、P-0002（方法↔代码未映射）。
- @human:owner 提出改用 OKF v0.2 规范，并要求支持个人论文笔记与感悟。
