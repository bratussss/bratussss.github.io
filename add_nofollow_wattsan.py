"""Add rel="nofollow" to every <a> linking to wattsan.com (Wattsan SEO request, 2026-12-03)."""
import pathlib, re, sys

TAG = re.compile(r'<a\s[^>]*href="https?://(?:www\.)?wattsan\.com[^"]*"[^>]*>', re.I)

def fix(tag):
    m = re.search(r'rel="([^"]*)"', tag)
    if m:
        vals = m.group(1).split()
        return tag if 'nofollow' in vals else tag.replace(m.group(0), f'rel="{" ".join(vals + ["nofollow"])}"')
    return tag[:-1] + ' rel="nofollow">'

assert fix('<a href="https://wattsan.com/x" target="_blank">') == '<a href="https://wattsan.com/x" target="_blank" rel="nofollow">'
assert fix('<a href="https://wattsan.com/" rel="noopener" class="b">') == '<a href="https://wattsan.com/" rel="noopener nofollow" class="b">'
assert fix('<a href="https://wattsan.com/" rel="nofollow">') == '<a href="https://wattsan.com/" rel="nofollow">'

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
total = 0
for p in list(root.rglob('*.html')) + list(root.glob('*.py')):
    if '.git' in p.parts or p.name == 'add_nofollow_wattsan.py':
        continue
    s = p.read_text(encoding='utf-8')
    new, n = TAG.subn(lambda m: fix(m.group(0)), s)
    if new != s:
        p.write_text(new, encoding='utf-8')
        total += n
print('tags touched:', total)
