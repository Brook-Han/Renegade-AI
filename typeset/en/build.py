# 英文书籍版排版：python-markdown -> WeasyPrint
# 用法：/usr/bin/python3 build.py && weasyprint book.html Renegade_AI_Catalyst_for_Human_Cognitive_Evolution_v5.9.pdf
import pathlib, re, markdown, html as H

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]

src = (ROOT / 'book' / 'Renegade_AI_v5.9.md').read_text(encoding='utf-8')
body = markdown.markdown(src, extensions=['extra','sane_lists','toc','smarty'], output_format='html5')
body = re.sub(r'<h1', '<h1 class="title"', body, count=1)

# --- 0) markdown 脚注 -> 段后「Note」内嵌注释块（WeasyPrint 脚注跨页会丢标记，故不用 float: footnote） ---
fn = dict(re.findall(r'<li id="fn:([^"]+)">(.*?)</li>', body, re.S))
fn = {k: re.sub(r'<a[^>]*class="footnote-backref".*?</a>', '', v, flags=re.S).strip()
      for k, v in fn.items()}
fn = {k: re.sub(r'^\s*<p>(.*)</p>\s*$', r'\1', v, flags=re.S) for k, v in fn.items()}
body = re.sub(r'<div class="footnote">.*?</ol>\s*</div>', '', body, flags=re.S)
body = re.sub(r'<sup id="fnref:([^"]+)">.*?</sup>',
              lambda m: f'<sup class="fnmark">{m.group(1)}</sup>', body, flags=re.S)
def _add_note(m):
    para, num = m.group(1), m.group(2)
    txt = fn.get(num, '')
    if not txt:
        return para
    return (para + f'\n<aside class="note"><span class="note-no">{num}</span>{txt}</aside>')
body = re.sub(r'(<p>(?:(?!</p>).)*?<sup class="fnmark">([^<]+)</sup>.*?</p>)', _add_note, body, flags=re.S)

def plain(s):
    return H.unescape(re.sub(r'<[^>]+>', '', s)).strip()

# --- 1) 审计日志式的 h1（全大写/十六进制）降级为排版节拍行，不再另起新页 ---
BEAT = re.compile(r'^(?:[A-Z0-9][A-Z0-9_:\-\. ]{6,}|HASH[:：].*)$')
def beat_sub(m):
    attrs, inner = m.group(2), m.group(3)
    t = plain(inner)
    if 'class="title"' in attrs:
        return m.group(0)
    if BEAT.match(t):
        return f'<p class="beat">{inner}</p>'
    return m.group(0)
body = re.sub(r'<h1([^>]*)>(.*?)</h1>', lambda m: re.sub(r'x','x','') or m.group(0), body)  # no-op guard
body = re.sub(r'<h1([^>]*)>(.*?)</h1>',
              lambda m: f'<p class="beat">{m.group(2)}</p>' if (('class="title"' not in m.group(1)) and BEAT.match(plain(m.group(2)))) else m.group(0),
              body, flags=re.S)

# --- 2) “Chapter X” 的 h1 打上 chapnum 类 ---
body = re.sub(r'<h1 id="(chapter-[a-z]+)">(.*?)</h1>',
              lambda m: f'<h1 id="{m.group(1)}" class="chapnum">{m.group(2)}</h1>',
              body, flags=re.S)

# --- 2b) References 包一层：悬挂缩进 + 左对齐，避免长 URL 两端对齐拉出空洞 ---
_m1 = re.search(r'<h1 id="references"', body)
_m2 = re.search(r'<h1 id="glossary"', body)
if _m1 and _m2:
    _seg = re.sub(r'<br\s*/?>', ' ', body[_m1.start():_m2.start()])
    body = (body[:_m1.start()] + '<section class="refs">\n'
            + _seg + '</section>\n' + body[_m2.start():])

# --- 2c) 前置部分的 h2 也接管页眉（否则沿用 “CONTENTS”） ---
_ci = body.find('<h1 id="chapter-')
if _ci > 0:
    body = body[:_ci].replace('<h2 ', '<h2 class="fm" ') + body[_ci:]

# --- 3) 目录：h1 + h2，章节号与章题合并为一行 ---
heads = [(lvl, hid, plain(inner)) for lvl, hid, inner in
         re.findall(r'<h([12])[^>]*id="([^"]+)"[^>]*>(.*?)</h\1>', body, re.S)]
rows, pending = [], None
for lvl, hid, t in heads:
    if not t or hid.startswith('chapter-') and lvl == '1' and t.lower().startswith('chapter '):
        if lvl == '1' and t.lower().startswith('chapter '):
            pending = t
        continue
    if lvl == '2' and pending:
        rows.append(('l1', hid, f'{pending} · {t}'))
        pending = None
        continue
    if lvl == '1' and t.startswith('Renegade AI:'):
        continue
    if lvl == '2' and len(t) > 40 and t.endswith('.'):
        continue
    rows.append(('l1' if lvl == '1' else 'l2', hid, t))

toc = ('<section class="toc">\n<h1 class="toc-title">Contents</h1>\n<table class="toc-tbl">\n'
       + '\n'.join(f'<tr class="{c}"><td class="t"><a href="#{h}">{H.escape(t)}</a></td>'
                   f'<td class="p"><a href="#{h}"></a></td></tr>' for c, h, t in rows)
       + '\n</table>\n</section>\n')

m = re.search(r'<hr ?/?>', body)
body = body[:m.end()] + '\n' + toc + body[m.end():] if m else toc + body

css = (HERE / 'style.css').read_text(encoding='utf-8')
doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Renegade AI: Catalyst for Human Cognitive Evolution (v5.9)</title>
<meta name="author" content="Brooks Han">
<style>{css}</style></head><body>
{body}
</body></html>"""
(HERE / 'book.html').write_text(doc, encoding='utf-8')
print('toc rows', len(rows))
