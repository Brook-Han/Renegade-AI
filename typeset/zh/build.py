# 中文书籍版排版：python-markdown -> WeasyPrint（需 CJK 字体）
# 用法：/usr/bin/python3 build.py && weasyprint book.html 叛逆AI_v5.9.pdf
import re, markdown, pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]

src = (ROOT / 'book' / 'Renegade_AI_v5.9_ZH-CN.md').read_text(encoding='utf-8')
html_body = markdown.markdown(
    src,
    extensions=['extra', 'sane_lists'],
    output_format='html5',
)
# 首个 h1 作为书名页标题
html_body = html_body.replace('<h1>', '<h1 class="title">', 1)

css = (HERE / 'style.css').read_text(encoding='utf-8')
html = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>叛逆 AI：人类认知进化的催化剂（5.9 版）</title>
<meta name="author" content="Brooks Han">
<style>{css}</style></head><body>
{html_body}
</body></html>"""
(HERE / 'book.html').write_text(html, encoding='utf-8')
print('html bytes', len(html))
