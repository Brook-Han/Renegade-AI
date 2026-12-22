# typeset — 书籍级 PDF 排版管线（英文 / 中文）

把 `book/` 里的 Markdown 正文排成可交付的 PDF。两个语言目录结构相同，只差正文与样式：

```
typeset/
├── en/  build.py  style.css   → book/Renegade_AI_v5.9.md
└── zh/  build.py  style.css   → book/Renegade_AI_v5.9_ZH-CN.md
```

## 依赖

- Python 3（含 `markdown`、`pyphen`）；`pyphen` 用于英文自动断词
- WeasyPrint 70.x（本仓库成品即由 `WeasyPrint 70.0` 生成，`Producer` 字段可核）
- 字体：英文用 Noto Serif；中文需 CJK 字体（本机为文泉驿正黑 / Noto Serif CJK 的回退链）

## 构建

```bash
cd typeset/en
python3 build.py                       # Markdown → book.html（内联 style.css）
weasyprint book.html ../../book/Renegade_AI_Catalyst_for_Human_Cognitive_Evolution_v5.9.pdf

cd ../zh
python3 build.py
weasyprint book.html ../../book/叛逆AI_v5.9.pdf
```

`build.py` 只做 Markdown → HTML 与少量结构化预处理，页面尺寸、字体、边距、页眉页码、目录页码全部由 `style.css` 决定。

## 当前成品（2026-12-22）

| 版本 | 页数 | 开本与版心 | 特征 |
| --- | --- | --- | --- |
| 英文 v5.9 | 331 页 | A4，11pt/17pt，左右 105pt、上 72/下 78pt，行宽约 76 字符 | 两端对齐 + pyphen 断词、章名页眉、2 页目录、小型大写章标签、参考文献悬挂缩进 |
| 中文 v5.9 | 235 页 | A4，11pt/20.35pt，四边约 62.7pt，行宽 42 字 | 两端对齐、章首页与目录、页码居中 |

## 设计约定（英文版）

- 正文 11pt / 17pt，两端对齐，`hyphenate-limit-chars: 7 3 4`、`hyphenate-limit-zone: 6%`
- 页眉 `string(chap)`：章页显示 `CHAPTER ONE` 之类的小型大写章标签；前置部分（How to Read / Preface / Prologue 等）显示各自标题
- 章首 `h1.chapnum` 用 `page: chapopen` 关掉页眉，随后 22pt 章题另起
- 封面 `@page :first` 抑制页眉页码
- 目录用 `target-counter(attr(href), page)` 自动取页码，章节号与章题合并为 `Chapter One · …` 一行
- 参考文献 `section.refs`：悬挂缩进、左对齐、`hyphens: none` + `overflow-wrap: break-word`，保证 URL 内不插断词符

## 已知陷阱（改样式前务必看）

1. **WeasyPrint 70 不认 `page-break-before/after/inside` 旧别名**，一律静默失效；必须写 `break-before/after/inside`。
2. **CSS 由 `build.py` 内联写进 `book.html`**；只改 `style.css` 不重跑 `build.py`，weasyprint 用的还是旧样式。
3. `re.search(r'<hr ?/?>')` 找目录插入点——markdown 输出的是 `<hr>`，用 `find('<hr />')` 会失败并把目录插到书名页之前。
4. `page: <named>` 与 `break-after: page` 叠加会让封面后的版本行单独成页；改用 `@page :first`。
5. 目录里用 HTML 实体 `&#183;` 再经 `escape()` 会输出字面实体，直接用真字符 `·`。
6. 标题正则要兼容属性顺序：`<h([12])[^>]*id="…"[^>]*>`，否则章节标题会整批漏出目录。
7. 正文里的 `AUDIT_2025_…`、`HASH:0x7F3A…` 这类全大写行是排版节拍，由 `build.py` 降级为 `p.beat`，不要当 h1。
8. 唯一一条脚注（Bostrom 案例）不排成页脚注——WeasyPrint 的 `float: footnote` 跨页时会丢掉续排标记，续文混进正文流。现改为段落后的 `aside.note` 注释块。
9. 中文版如果出现缺字方框，先查字体回退链，再查 `style.css` 里的 `font-family`。

## 校验

```bash
python3 - <<'PY'
import pymupdf; d=pymupdf.open('book/…v5.9.pdf')
print(d.page_count, d.metadata['producer'])
PY
```

正文同源性：PDF 文本词数应与 `book/Renegade_AI_v5.9.md`（117,557 词）在扣除目录、页眉、页码后大致相当（当前 120,7xx）。
