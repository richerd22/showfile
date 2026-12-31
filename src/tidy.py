"""Last step after a build: remove footnote return arrows that have nowhere to go on their page, and repair stray anchors.
A footnote cited in several chapters gets an arrow for each one; only the arrows for this page can work here."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = {'/boston/#who-is-bostons-nightlife-czar': '/boston/#who-is-boston-s-nightlife-czar'}
def main():
    gone = pages = 0
    for r, d, f in os.walk(ROOT):
        d[:] = [x for x in d if x not in ('.git', 'src', 'node_modules')]
        for x in f:
            if not x.endswith('.html'): continue
            p = os.path.join(r, x); t = o = open(p, encoding='utf-8').read()
            ids = set(re.findall(r'\bid="?([^"\s>]+)', t))
            def keep(m):
                nonlocal gone
                if m.group(1) in ids: return m.group(0)
                gone += 1; return ''
            t = re.sub(r'(?:&#160;|&nbsp;|\u00a0)?<a class="footnote-backref" href="#([^"]+)"[^>]*>[^<]*</a>', keep, t)
            for a, b in FIX.items(): t = t.replace(a, b)
            m = re.search(r'class="skip" href="#([^"]+)"', t)
            if m and m.group(1) not in ids:
                n = next((i for i in re.findall(r'\bid="(sec-[^"\s]+)', t)), None)
                if n: t = t.replace(f'class="skip" href="#{m.group(1)}"', f'class="skip" href="#{n}"', 1)
            if t != o: open(p, 'w', encoding='utf-8').write(t); pages += 1
    print(f"tidy: {gone} dead arrows removed, {pages} pages changed")
if __name__ == '__main__': main()
