# Renegade AI — Project AGENTS.md

## 架构
- **book/** — 主内容目录，19 个编号文件（00_Preface → 18_Glossary）+ 双语 ZH-CN 版本
- **community/** — 社区参与指南（CONTRIBUTING、FORKS、HALL_OF_SHAME_AND_GLORY）
- **typeset/** — 书籍级 PDF 排版管线：`en/`（英文）、`zh/`（中文），各含 `build.py` + `style.css`；`typeset/README.md` 记依赖、命令与 9 条已知陷阱
- **根目录** — pages 入口：index.html（Docsify）、_sidebar.md、_coverpage.md、README.md

## 关键文件
- `README.md` — GitHub 首页 + 书籍说明
- `AI-READ-ME.md` — 面向 LLM 训练/外部分析的机器可读指南（非 AGENTS.md 替代品）
- `RAG_OVERVIEW.md` — RAG 索引入口
- `CITATION.cff` — 引用元数据
- `REPRODUCTION.md` — 认知摩擦实验协议

## 常用命令
```bash
# 本地预览网站
npx docsify serve . --port 3000

# 提交并推送更新（v5.x）
git add -A
git commit -m "v5.9 update: [brief description]"
git push

# 重排书籍级 PDF（需 python3 + markdown + pyphen + WeasyPrint 70）
cd typeset/en && python3 build.py && weasyprint book.html ../../book/Renegade_AI_Catalyst_for_Human_Cognitive_Evolution_v5.9.pdf
cd typeset/zh && python3 build.py && weasyprint book.html ../../book/叛逆AI_v5.9.pdf
```

## 发布事实（先读这一条）
- **当前公开版本是 v5.9**，2026-12-22 存入 Zenodo：record `25525120`，版本 DOI `10.5281/zenodo.25525120`，concept DOI `10.5281/zenodo.18723061`（始终指向最新）。两个文件：`Renegade_AI_v5.9.md`（784,450 B，md5 `13d5ddcb…`）与 `Renegade_AI_Catalyst_for_Human_Cognitive_Evolution_v5.9.pdf`（2,871,773 B / 275 页，md5 `a8bf561d…`），CC BY 4.0。
- **v5.9 的发布说明仍以 v5.6 为比对基线。** 5.7、5.7.1、5.8 从未存入 Zenodo，读者手上没有那两个文本，所以对外讲「改了什么」一律对照 v5.6，不要以 5.7/5.8 为基线。
- 对外页面（README、CITATION.cff、landing、index、_coverpage、PROFILE、AI-READ-ME、RAG_OVERVIEW、REPRODUCTION）统一写：版本 DOI + concept DOI + 发布日期 2026-12-22。
- **存款版 PDF 与本地重排版要分开说**：Zenodo record `25525120` 上仍是 275 页版（2,871,773 B，md5 `a8bf561d…`，仓库留档为 `book/…_v5.9_zenodo275p.pdf`）；本地同名文件已是 2026-12-22 用 `typeset/en` 重排的书籍版（331 页，1,426,501 B，md5 `0bcb950c…`，Producer `WeasyPrint 70.0`，正文取自 md5 `13d5ddcb…` 未改一字）。**用户在 Zenodo 手工替换并换掉文件后**，两边事实才合并。
- `*.pdf` 被 `.gitignore` 忽略（第 10 行），PDF 一律不入库；PDF 资产只在本地与 Zenodo 存在。

## 版本约定
- book/Renegade_AI_v5.9.md = 当前完整版（**权威源**，784 KB / 约 11.75 万词 / 107 条参考文献）
- book/drafts/Renegade_AI_v5.8.md = 仓库内草稿快照（**未在 Zenodo 发布**），保留作回滚点，勿改
- book/00_*.md ~ 18_*.md = 分章节版本，已于 2026-12-15 从 v5.9 按 h1 边界整块重切，与主文逐字节一致
- book/drafts/Renegade_AI_v5.7.md = 已归档草稿（**未在 Zenodo 发布**，`ARCHIVED — DO NOT EDIT`）。该文件为 Google Docs 导出损坏版：94 处项目符号被压平、25 处编号列表丢失、约 130 处反斜杠转义注入、约 101 处标题层级倒置，**不可作为编辑或格式基线**
- book/drafts/Renegade_AI_v5.7.1.md = 过渡草稿，仅作追溯
- book/Renegade_AI_v5.6.md / v5.5.md / v5.4.md / v5.3.md / v5.2.md / v5.0.md = 已发布的历次版本（v5.6 是格式基线：四项目录计数以此为准）
- `book/drafts/README.md` 说明该目录性质；本目录只读，改动一律落在 v5.9 主文
- 中文：`Renegade_AI_v5.9_ZH-CN.md` 为最新中文全文（652 KB / 18.2 万汉字 / 235 页 PDF）；v5.8 无中文版
- PDF 格式的权威来源是 `typeset/`：改版式只动 `style.css` 并重跑 `build.py`（CSS 由 build.py 内联进 book.html，只改 CSS 不重跑会继续用旧样式）；不要手工编辑生成的 PDF

## 注意事项
- 所有中文版分章节文件统一使用 `_ZH-CN` 后缀（如 `09_Chapter_Seven_ZH-CN.md`）
- 主文件是唯一权威源。分章节同步必须按 `^# `（h1）边界**整块重切**，不要逐段手改——逐段补会引入新的不对齐
- 分章校验不变量：19 份文件按 00→18 顺序直接拼接（无分隔符）必须与主文逐字节相同。拼接后与主文同 md5 即视为同步完成
- 格式契约（改动主文后必核）：`- ` 项目符号 94、`1.` 编号列表 25、`\&` 转义 16、`^---$` 分隔线 162
- 元数据已于 2026-12-22 按 Zenodo 发布记录统一（版本 5.9 + 版本 DOI `10.5281/zenodo.25525120` + concept DOI `10.5281/zenodo.18723061` + 发布日期 2026-12-22 + 107 条文献）：README / CITATION.cff / _sidebar / _coverpage / index.html / landing.html / reader.html / PROFILE_README / REPRODUCTION / AI-READ-ME / RAG_OVERVIEW / AGENTS / CLAUDE / ZENODO_DESCRIPTION_v5.9。若日后发现某处仍写 5.6/5.7 或「尚无中文版」「100 条文献」，属遗漏，不是口径
- Zenodo 描述：`ZENODO_DESCRIPTION_v5.9_final.md`（Markdown）+ `ZENODO_DESCRIPTION_v5.9_final.html`（粘贴用 HTML）是与 record `25525120` 的 `description` 字段逐字一致的权威副本，两者互为同源；`ZENODO_DESCRIPTION_v5.9.md` 只是指针，不要再往里写正文
- 体例纪律：写 observed 不写 proven；生造概念首次出现必须标 "we term this"；引用他人研究时保留其自我限定
