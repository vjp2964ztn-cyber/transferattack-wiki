# 论文知识库维护手册

## 读之前先读宪法

每层目录都有一份 `spec.md`，写的是「什么样的内容配留在这里」。进入任何目录前，从 `wiki/` 到该目录，把路径上所有 `spec.md` **由外向内**读完。

以读 gradient-based 的一篇论文为例，要依次读：

```
wiki/spec.md
wiki/adversarial-examples/spec.md
wiki/adversarial-examples/gradient-based/spec.md
wiki/adversarial-examples/gradient-based/papers/spec.md
wiki/adversarial-examples/gradient-based/papers/<slug>/spec.md
```

每层 `index.md` 顶部有一行指向本层 spec，顺着走即可，不需要记路径。

**冲突仲裁**：下层写了 `overrides: Rn` 的，以该条为准；没写的，以 `wiki/spec.md` 为准。下层想放宽规则必须显式覆盖并给出理由，理由要能被反驳。

**编号是槽位**：同一编号在全库指同一件事（`R2` 永远是「不算证据」）。方向层的 `R2` 是同一判据收窄到本方向，不是另一条规则。看到同号时按「同一条规则、更小的适用范围」理解；若某层的同号确实在讲别的事，那是编号漂移，应改编号而不是就地沿用。

三层分工不要混：`spec.md` 管内容效力与判断，`schema/` 管格式，本手册管操作命令。

**宪法由人定稿**。`status: draft` 的 spec 只是草案。确认动作只有一个：

```bash
python wiki/scripts/spec.py --confirm wiki/spec.md --by human:<标识>
```

它写入 `confirmed` 并升 `stable`。`wiki_check.py` 会拒绝「`stable` 却没有 `human:` 确认记录」的 spec——agent 不得代填，因为自己写规则自己遵守等于没有约束。

## 从 Wiki 首页的「论文类型」选领域和子方向

首页可直接进入各方向的论文清单和个人思考，也可查看术语、模板和跨方向思考。读候选页的 frontmatter，沿 `related` 找相关记录，沿 `sources` 核对证据。[Wiki 首页](wiki/index.md)

归档、重抽或通读论文时，同一会话主动把原文里反复使用的术语和搭配写入 Wiki。撰写、翻译或改写论文前，先查相关方向与领域的术语表。[从论文沉淀写作用语](#从论文沉淀写作用语)

## 运行环境

在 Linux 或 macOS 的仓库根目录执行，使用 Python 3.10 或更新版本。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 投喂论文与附件

按论文的主要研究问题选定子方向。[方向配置](wiki/schema/catalog.yaml)

```bash
python wiki/scripts/wiki.py ingest adversarial-examples/gradient-based \
  --title "论文的原文标题" --slug paper-title --file /path/to/paper.pdf \
  --section abstract=1 --section introduction=1 --section method=3 \
  --section experiment=5 --section conclusion=8 --section reference=9
```

- `--file` 归档本地 PDF。`--url` 支持 PDF 直链和 arXiv 摘要链接。两者同时提供时，使用本地文件并记录原文地址。
- 投喂时脚本从 PDF 文本层识别标题，提取对应章节的文字和嵌入图像。可重复传入 `--section NAME[=PAGE[:LINE]]` 选择或标定章节，用 `python wiki/scripts/paper_pdf.py /path/to/paper.pdf` 查看标题的 PDF 页码与提取行号。扫描件须先 OCR。
- 对矢量图或多面板图，传入 `--figure NAME=SECTION,PAGE,LEFT,TOP,RIGHT,BOTTOM`；坐标以 PDF 左上角为原点，单位为点。脚本生成 PNG 并链接到指定章节。`--asset` 仍可归档外部附加材料。

阅读时先从论文索引选择章节。机器提取的内容在「原文」区块，公式、表格和多栏顺序需对照 PDF。证据说明与个人判断写入 `thoughts/`，用 `related` 指回章节。需要重抽既有论文时运行 `python wiki/scripts/wiki.py extract <论文目录>`，脚本会沿用 `extraction.json` 中的提取参数并保留原文区块以外的内容。[论文目录示例](wiki/adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/index.md)

### 论文入库技能

`skills/` 中的技能仅供 agent 对照论文原文拆解并撰写入库内容时使用。

拆解时按问题深度选档：通读方法与结果用 `paper-read` 的 `read` 档，判断结论是否站得住用 `deep` 档。它产出英文分析，落库仍按本库六节写中文；`skim` 档不能证明方法可靠性，不得直接写入速览。区分作者声称、自己的解释、代数自洽性检查与复现证据，前三者分别对应 `[作者]`、`[我的]`、`[待核]`。[paper-read](skills/paper-read/SKILL.md)

写速览、术语用法或归档说明时，可用 `anti-defensive-writing` 让表述更直接，同时准确保留原文的事实、数据、适用范围和不确定性。[anti-defensive-writing](skills/anti-defensive-writing/SKILL.md)

读取、检索、引用或核验 Wiki 既有内容时，只依照库内的 `spec.md` 和证据链，禁止加载 `paper-read` 与 `anti-defensive-writing`。回答「库里某页写了什么」不能拿 `paper-read` 的分析顶替已有页面，那是把原文重读一遍，绕过了本库的证据链。

### 创意与感悟技能

用 `idea-forge` 从库内已有材料生成候选创意与感悟。它只读库内页面（速览、笔记、问题、评测口径），**不读 PDF 原文**——需要回到原文核实时，按上一节的规则用 `paper-read`。

**投喂不产感悟。** 单篇只能给出它自己写进局限里的东西，那是全文最浅的一层；创意要的是跨篇模式，至少三篇同类设定才成型。投喂留下的是原料：结构化的「设定」表、带位置的「待核」、结果数字。投喂脚本在本方向满 3 篇时会提示跑 `matrix`，没满不提示。

```bash
python wiki/scripts/idea_forge.py matrix  # 跨篇设定矩阵：哪一维所有篇取同一个值、哪一维还没统一
python wiki/scripts/idea_forge.py scan    # 汇总矩阵、各篇待核、笔记、问题、已排除项
python wiki/scripts/idea_forge.py check   # 检查猜想有无来路、影响、判定阈值、查新记录
```

矩阵里的五种信号对应五种下一步：`全同` 是没被探索的维度（H-0002 就是从「T 五篇都等于 10」来的）；`二分` 指出少数侧那篇，先确认是笔误、简写（`16` 与 `16/255` 这种）还是真的不同；`n 种写法` 说明这一维五篇各写各的、还比不了；`自由文本` 是数字混在句子里，机器读不出可比性，只能人读；`单篇` 可能那篇自己引入的新维度。它比的是字符串，判不出同义简写——`二分` 一律要人确认。

四个镜头文件：[五镜头问法](skills/idea-forge/references/lenses.md)、[查新判定上限](skills/idea-forge/references/novelty-gate.md)、[已排除清单](skills/idea-forge/references/dead-ends.md)、[技能正文](skills/idea-forge/SKILL.md)。

每个候选的成本全景要含实测吞吐换算的墙钟区间。没标定过就跑 `python wiki/scripts/calibrate.py`，按 `(T, N)` 组合各标一次，口径见[评测协议](wiki/adversarial-examples/thoughts/evaluation-protocol.md)的「成本」一节。标定值是这台机器这个配置的，换环境重标。

五条硬规矩：**生成阶段只记不判**，五镜头扫完才过门；**候选不超过 15 条**，超出说明在凑数；**不凭印象淘汰**，淘汰必须落到 `dead-ends.md` 并写明依据；**ABANDON 必须点名一篇已发表论文**，说不出论文名就只能判 PROCEED；**影响栏填不出的候选直接淘汰**，说不出会改谁的做法就只是复述已知结论。猜想的 `related` 至少要指向一条 `notes/` 或 `problems/`，来路不能是空的。

### 从论文沉淀写作用语

1. 读摘要、引言、方法和实验原文时，留意作者反复用来描述同一概念、操作、设定或结果的说法。收录可用于写作的术语和固定搭配，例如 `stabilize update directions`。同一篇论文反复使用的说法就可以收录。投喂脚本列出的缩写供查找线索，逐项用正文判断。
2. 对照所属方向和领域的 `glossary.md`。新用语登记到方向表，写明统一英文说法、需要时的中文译名，以及指向英文原文的章节或 PDF 页码。已有同义条目时，沿用原条目并补充出处或搭配。含义、对象或度量口径不同的说法保留区别。
3. 用 `glossary.py add` 新增条目，已有条目直接更新。读完当前论文后实际写入，并运行 `python wiki/scripts/glossary.py check <领域/方向>` 校验。投喂完成前检查术语表是否已更新，或相关用语是否已经有条目和出处。
4. 后续写作先查统一说法及其出处。同一概念在全文沿用同一术语，保留原文中自然且符合当前语境的搭配。校稿时把指同一概念的临时改写归回术语表中的说法。写完后跑 `glossary.py lint` 反查自己有没有踩到「不要写成」那一列。

**缩写与方法名不进术语表。** 每张术语表里有两类表：「术语表」说一个概念该怎么写，「方法名与缩写」说一个方法叫什么。`SID`、`SAFER`、`SI-NI-FGSM` 属于后者，用 `--kind abbrev` 登记；`变换次数`、`局部不变性` 属于前者。判据是术语列——纯 ASCII 的缩写进方法名表，含中文的概念留在术语表，`check` 按这条硬判，报错就是放错了节。

**`lint` 分两档退出码。** 英文写法按「不要写成」写就是失败；中文只提醒，因为中文没有词边界，`白盒成功率` 会被子串匹配判成 `成功率`。误报靠 [`wiki/schema/glossary-allow.yaml`](wiki/schema/glossary-allow.yaml) 的白名单压掉——只登记"更长写法里包含该词但含义不同"的搭配（`迁移成功率`、`闭源模型`），不登记个人习惯；白名单里的词若已不在任何「不要写成」列，`lint` 会提示过期。中文这一档要人看，`--strict` 才会让它算失败。

**领域表分三档，不是二元对错**：`首选` 是全库统一写法；`可用` 是文献里也成立、引用原文时不必改的写法；`不要写成` 是会让人读错词义、或一眼看出不熟悉这个领域的写法。例如干净图一栏，`clean image` 首选，`benign image` 可用，`raw image` 不要写成——raw 指未经预处理的原始文件，在变换类方法里还专指"未做变换的图"，与"未加扰动"不是一件事。

判一个词该进哪一档，用[领域术语表](wiki/adversarial-examples/glossary.md#收录判据)的三条判据：混用造成实质错误、词义精度、领域惯例。走第三条时必须写出"为什么不是另一个词"，说不出理由的属于口味，不进表。依据优先引库内论文的章节或页码。

### 生成供人阅读的中文译本

每次由 agent 投喂论文时，先执行 PDF 提取和 Wiki 校验，再由本次会话的 LLM 生成简体中文译本。终端中的 Python 负责归档、提取、输出当篇提示词和校验。既有论文重新提取后，在同次会话核对并更新受影响的译文。

1. `ingest` 或 `extract` 成功后，执行其输出的 `python wiki/scripts/wiki.py translation-prompt <Wiki 论文目录>`。该命令从当前提取清单列出 PDF、英文抽取稿、起始页与译文路径，并读取[公共翻译提示词](wiki/template/paper-zh-CN.txt)。
2. 由当前会话的 LLM 按[公共论文模板的中文译本一节](wiki/template/paper.md#中文译本)写入完整译文，在 `human/zh-CN/<领域>/<子方向>/<论文 slug>/` 保存目录和同名章节，更新[中文译本总目录](human/zh-CN/index.md)。
3. 逐节对照 PDF 核对译文，再运行提示词列出的 `python wiki/scripts/translation_check.py <Wiki 论文目录>`。它核对总目录入口、章节覆盖、PDF 页码链接和图片链接。通过原文和译本校验后，再报告论文投喂完成。

## 创建个人思考

```bash
paper=/adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum
python wiki/scripts/wiki.py new adversarial-examples/gradient-based \
  --title "我的阅读问题" --slug reading-question --by human:your-id \
  --source "$paper/method.md" --related "$paper/experiment.md"
```

思考页写入所属方向的 `thoughts/`，使用 `type: Reflection`。先写论断和依据，再按问题选用优点、缺点、不足与边界、新颖性、改进方向或待核问题。`--source` 记录证据，`--related` 可重复使用以关联库内章节。`--by` 写入 `generated.by`，用户可填 `human:标识`，agent 可填 `名称/版本`。[个人思考模板](wiki/template/reflection.md)

## 填写跨方向思考

涉及多个方向的内容写入领域的 `thoughts/`。按目的选模板，复制示例 frontmatter 到新页并填实值，保留模板中的必填章节。记录资料来源与作者，按需用 `related` 关联现有章节或思考页。[跨方向思考模板](wiki/adversarial-examples/thoughts/template/index.md)

| 记录 | 目录 | 何时使用 |
|---|---|---|
| `Reflection` | `thoughts/notes/` | 写阅读判断或问题来路。运行 `python wiki/scripts/wiki.py new adversarial-examples --title <标题>` 可生成提纲。 |
| `Hypothesis` | `thoughts/hypotheses/` | 已能说明条件、对照和怎样判定结果。 |
| `Problem` | `thoughts/problems/` | 发现有证据且影响解释或复现的缺口。保留已用编号，新页采用 `P-0000-<slug>.md` 形式。 |

## 刷新索引与校验

```bash
python wiki/scripts/wiki.py index
python wiki/scripts/wiki.py index --check
python wiki/scripts/wiki_check.py --json
python wiki/scripts/spec.py --check      # 缺 spec.md 的目录
python wiki/scripts/spec.py --status     # 每份 spec 的状态与确认人
python wiki/scripts/glossary.py check    # 术语表结构、重复条目、跨行矛盾、缩写放错节
python wiki/scripts/glossary.py lint     # 反查 thoughts 与 digest 里用了「不要写成」的说法；--strict 让中文也算失败
python wiki/scripts/digest.py check     # 论文速览是否还有未填槽位
python wiki/scripts/idea_forge.py check # 猜想的来路、影响栏、判定阈值、查新记录
python wiki/scripts/idea_forge.py matrix # 跨篇设定矩阵，看哪些维度被锁死、哪些还没统一
python wiki/scripts/translation_check.py # 同上第五层，单独查某篇或看逐篇结果
```

手工编辑后刷新索引，并运行全量校验。`wiki_check.py` 默认跑五层：`okf`、`schema`、`links`、`spec`、`translation`，也可用 `--layer` 单独运行一层。`translation` 层逐篇核对中文译本：缺整个目录、缺章节、多出章节、总目录入口、页码与图片链接都在这里报，缺目录时不再逐章刷屏。投喂只做提取不产译文，漏掉的一篇会在下一次全量校验里变成错误，而不是等人翻目录时才发现。

`spec` 层校验每份 `spec.md` 的继承链：`extends` 是否可达根宪法、是否成环、`overrides` 指向的编号是否存在、覆盖是否写了理由、`review_after` 是否过期、是否缺禁止段、`status: stable` 是否有人类确认记录。Schema 校验同时重读 PDF，核对提取清单、原文区块、起始页和生成图片。链接检查验证本地目标、锚点、脚注及来源 ID，外部 URL 检查格式。

投喂完成的判据是五项同时成立：索引无需刷新、`wiki_check.py` 零错误、速览无 TODO、术语表已补本方向用语、`translation_check.py` 通过本篇。任何一项缺失都不算投喂完成。

`glossary.py check` 会指出本方向哪些论文还没出现在术语表的「出处」列。每篇论文可对应多个条目，覆盖检查用于定位尚未登记的论文。

## 先读速览，再翻章节

每篇论文目录有一份 `digest.md`，是给下一个 agent 的入口页：一句话主张、设定表、方法要点、带定位的结果、局限、待核。**读一篇论文先读它**，通常不必立刻翻章节页。它同时是论文首页的第一组链接。

`wiki.py ingest` 会自动生成速览骨架并补 `spec.md`，但骨架是空的。填之前先取指令：`python wiki/scripts/digest.py prompt <论文目录>`。状态检查用 `digest.py check`，它会指出还有几处 TODO、几行空单元格，以及已填但 `coverage` 仍为 `stub` 的页。

速览是判断，不是摘要。`[作者]` 标作者声称，`[我的]` 标读出来的判断，`[待核]` 标 PDF 里确认不了的——三者混写，下一个读者就分不清哪句能引用。

在 [log.md](wiki/log.md) 记录归档、阅读思考或核验变更，保留原有日志日期与问题编号。

## 检索与核验

- Agent 检索以 `wiki/` 为范围，按 Wiki 目录和 `related` 读取英文原文。例行扫描、索引、证据引用和检索上下文均排除 `human/zh-CN/`。
- `coverage: stub` 只表示待整理。引用 `draft` 或无 `verified` 的页面时标明待核，`deprecated` 仅用于历史。
- 信任等级由 `verified` 推导。有人类核验为 `human-reviewed`，仅工具或流程核验为 `machine-confirmed`，缺核验记录为 `unverified`。按实际完成的核查范围说明信任等级。
- 可追溯的结论带页面路径、信任等级和原文位置。阅读者判断及待检验假设按其原有性质引用。
- 实现类主张应核对实际代码和版本。`implementation_hint` 保留路径线索，查明后补可访问的实现引用。
- 有文件、证据和实际影响的问题写到对应领域的 `thoughts/problems/`。对已被推翻的结论先记录证据，在 `related` 回链原页并降为 `draft`。关闭问题时写清验证如何完成。`Finding` 需要来源与人的核验。

目录、页面格式与校验规则见 [ARCHITECTURE.md](ARCHITECTURE.md)。

## WikiSkill 演化工作区

`raws/` 与 `wiki/agent/` 是 agent 技能演化区，不属于 OKF bundle；`wiki/scripts/` 已跳过 `wiki/agent/**`，它不参与五层校验，也不要当领域知识引用。查库使用 `skills/wiki-read`（`role: read`），`paper-read` / `idea-forge` / `anti-defensive-writing` 已标为 `role: build`，仅用于构建，不得替代读取。运行与门控规则见 [raws/README.md](raws/README.md)。
