# 论文知识库维护手册

从 Wiki 首页的「论文类型」选领域和子方向。首页可直接进入各方向的论文清单和个人思考，也可查看术语、模板和跨方向思考。读候选页的 frontmatter，沿 `related` 找相关记录，沿 `sources` 核对证据。[Wiki 首页](wiki/index.md)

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
```

手工编辑后刷新索引，并运行全量校验。可用 `--layer okf`、`--layer schema` 或 `--layer links` 单独运行一层。Schema 校验同时重读 PDF，核对提取清单、原文区块、起始页和生成图片。链接检查验证本地目标、锚点、脚注及来源 ID，外部 URL 检查格式。

在 [log.md](wiki/log.md) 记录归档、阅读思考或核验变更，保留原有日志日期与问题编号。

## 检索与核验

- Agent 检索以 `wiki/` 为范围，按 Wiki 目录和 `related` 读取英文原文。例行扫描、索引、证据引用和检索上下文均排除 `human/zh-CN/`。
- `coverage: stub` 只表示待整理。引用 `draft` 或无 `verified` 的页面时标明待核，`deprecated` 仅用于历史。
- 信任等级由 `verified` 推导。有人类核验为 `human-reviewed`，仅工具或流程核验为 `machine-confirmed`，缺核验记录为 `unverified`。按实际完成的核查范围说明信任等级。
- 可追溯的结论带页面路径、信任等级和原文位置。阅读者判断及待检验假设按其原有性质引用。
- 实现类主张应核对实际代码和版本。`implementation_hint` 保留路径线索，查明后补可访问的实现引用。
- 有文件、证据和实际影响的问题写到对应领域的 `thoughts/problems/`。对已被推翻的结论先记录证据，在 `related` 回链原页并降为 `draft`。关闭问题时写清验证如何完成。`Finding` 需要来源与人的核验。

目录、页面格式与校验规则见 [ARCHITECTURE.md](ARCHITECTURE.md)。
