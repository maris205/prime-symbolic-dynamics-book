"""Build the book's offline map. Uses Python 3.10+ and the standard library."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / 'tools'


def slug(text):
    # Ideographic spaces in book headings disappear on GitHub.
    return re.sub(r'[^\w -]', '', text.lower()).replace(' ', '-')


def index_book():
    sections, anchors = [], {}
    for path in sorted((ROOT / 'chapters').glob('[123]-[0-9]*.md')):
        n = int(path.name.split('-')[1])
        name = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding='utf-8-sig').strip()
        heading = text.splitlines()[0].removeprefix('# ')
        anchors[name] = set(re.findall(r'<a id="([^"]+)"', text))
        anchors[name].update(slug(m) for m in re.findall(r'^#{1,5} (.+)$', text, re.M))
        main = re.search(r'§(\d+\.\d+)\s+(.+)', heading)
        if main:
            items = [(*main.groups(), '', text)]
        else:
            heads = list(re.finditer(r'^## (?:§)?((\d+\.\d+)\s+(.+))$', text, re.M))
            items = []
            for i, m in enumerate(heads):
                end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
                tag = re.search(r'<a id="([^"]+)"></a>\s*$', text[:m.start()])
                anchor = tag[1] if tag else slug(m[1])
                items.append((m[2], m[3], '#' + anchor, text[m.start():end]))
            if not items:
                label, title = heading.split('　', 1)
                items = [(str(n) + '·' + label.split('章', 1)[1], title, '', text)]
        for number, title, fragment, body in items:
            if int(re.split(r'[.·]', number)[0]) != n:
                raise ValueError((name, number))
            # Only index named items, never infer proof status from a file's title.
            topics = re.findall(r'^\*\*([^*\n]{1,86}?)。\*\*', body, re.M)
            headings = re.findall(r'^##+ [一二三四五六七八九十]+　(.+)$', body, re.M)
            topics = [t for t in topics if re.match(r'^(定理|命题|引理|推论|定义|问题|反例|猜想|假设|例|实验|构造|注记|开放问题)\s*\d', t)]
            keys = ' · '.join(t for t in topics + headings if not any(c in t for c in '[$<'))
            sections.append(dict(n=n, no=number, title=title, file=name+fragment, keys=keys))
    sections.sort(key=lambda r: (r['n'], int(r['no'].split('.')[1]) if '.' in r['no'] else 100000, r['no']))
    for n in range(1, 13):
        seq = [int(s['no'].split('.')[1]) for s in sections if s['n']==n and '.' in s['no']]
        if not seq or seq != list(range(1, max(seq)+1)):
            raise ValueError((n, 'Check duplicate or missing numbers', seq[:15], set(range(1,max(seq)+1))-set(seq)))
    return sections, anchors


def build():
    chapters = json.loads((TOOLS/'roadmap_content.json').read_text(encoding='utf-8'))
    sections, anchors = index_book()
    assert [c['n'] for c in chapters] == list(range(1,13))
    template = (TOOLS/'roadmap.template.html').read_text(encoding='utf-8')
    targets = [s['file'] for s in sections]
    for c in chapters:
        for entry in c['read']:
            assert entry['file'].split('-')[1] == str(c['n'])
            targets.append(entry['file'])
    for target in targets:
        name, _, tag = target.partition('#')
        if name not in anchors or tag and tag not in anchors[name]:
            raise ValueError(target)
    for link in re.findall(r'href="([^"#]+\.md)"', template):
        assert (ROOT/link).is_file(), link
    for key in re.findall(r'data-ref="([\d.]+)"', template):
        assert any(row['no'] == key for row in sections), key
    payload = json.dumps(dict(chapters=chapters, sections=sections), ensure_ascii=False, separators=(',',':'))
    assert template.count('@@DATA@@') == 1
    print(len(anchors), 'files,', len(sections), 'entries,', len(targets)-len(sections), 'reading links')
    return template.replace('@@DATA@@', payload.replace('<', r'\u003c'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='fail if roadmap.html is stale')
    out = ROOT/'roadmap.html'
    page = build()
    if parser.parse_args().check:
        if not out.exists() or out.read_text(encoding='utf-8') != page:
            raise SystemExit('Please run python tools/build_roadmap.py')
    else:
        out.write_text(page, encoding='utf-8', newline='\n')
