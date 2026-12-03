"""Footer per Wattsan's request (2026-12-03): no wattsan.com category links; one nofollow brand mention.
Equipment column points to bratus.lv collections instead."""
import pathlib, re

B = 'https://bratus.lv'
def machines(h, en, items):
    pre = B + ('/en' if en else '')
    links = '\n'.join(f'      <a href="{pre}/collections/{c}" target="_blank">{t}</a>' for c, t in items)
    return f'<div class="footer-col">\n      <h5>{h}</h5>\n{links}\n    </div>'

LV_M = machines('Iekārtas', False, [('wattsan-co2-lazergravetaji-1', 'CO2 Lāzeri'), ('wattsan-markesanas-iekartas-1', 'Marķieri'), ('wattsan-cnc-frezes-1', 'CNC Frēzes')])
EN_M = machines('Machines', True, [('wattsan-co2-lazergravetaji-1', 'CO2 Lasers'), ('wattsan-markesanas-iekartas-1', 'Markers'), ('wattsan-cnc-frezes-1', 'CNC Routers')])
W = '<a href="https://wattsan.com/" target="_blank" rel="nofollow">Wattsan</a>'
LV_W = f'<div class="footer-col">\n      <h5>Wattsan</h5>\n      <p>Oficiālais {W} dīleris Latvijā</p>\n      <a href="{B}" target="_blank">bratus.lv</a>\n    </div>'
EN_W = f'<div class="footer-col">\n      <h5>Wattsan</h5>\n      <p>Official dealer of {W}</p>\n      <a href="{B}/en" target="_blank">bratus.lv</a>\n    </div>'

COL = lambda h: re.compile(r'<div class="footer-col">\s*<h5>' + h + r'</h5>.*?</div>', re.S)

def fix(s, en):
    s, a = COL('Machines' if en else 'Iekārtas').subn(lambda m: EN_M if en else LV_M, s, count=1)
    s, b = COL('Wattsan').subn(lambda m: EN_W if en else LV_W, s, count=1)
    return s, a + b

n = 0
for p in list(pathlib.Path('.').rglob('*.html')) + [pathlib.Path('update_footers.py')]:
    if '.git' in p.parts: continue
    s = p.read_text(encoding='utf-8')
    new, k = fix(s, p.parts[0] == 'en')
    assert k == 2 or p.suffix != '.html', f'{p}: replaced {k}/2 columns'
    if new != s: p.write_text(new, encoding='utf-8'); n += 1
print('files changed:', n)
